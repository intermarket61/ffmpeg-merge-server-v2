// Fire Stick phone remote. No dependencies: needs Node 18+ and adb.
const http = require('http');
const fs = require('fs');
const os = require('os');
const net = require('net');
const path = require('path');
const crypto = require('crypto');
const { execFile } = require('child_process');

const PORT = Number(process.env.PORT) || 8765;
const CONFIG = process.env.REMOTE_CONFIG || path.join(__dirname, 'config.json');
const PAGE = fs.readFileSync(path.join(__dirname, 'remote.html'));

const KEYS = {
  up: 19, down: 20, left: 21, right: 22, ok: 23,
  home: 3, back: 4, menu: 82,
  rewind: 89, playpause: 85, forward: 90,
  volup: 24, voldown: 25, mute: 164,
  power: 26, backspace: 67, enter: 66,
};

const local = path.join(__dirname, 'platform-tools', process.platform === 'win32' ? 'adb.exe' : 'adb');
const ADB = process.env.ADB || (fs.existsSync(local) ? local : 'adb');

let config = {};
if (fs.existsSync(CONFIG)) config = JSON.parse(fs.readFileSync(CONFIG, 'utf8'));
function save() { fs.writeFileSync(CONFIG, JSON.stringify(config, null, 2), { mode: 0o600 }); }
if (!config.token) { config.token = crypto.randomBytes(12).toString('hex'); save(); }

class UserError extends Error {}

function adb(args) {
  return new Promise((resolve, reject) => {
    execFile(ADB, args, { timeout: 10000, windowsHide: true }, (err, stdout, stderr) => {
      const out = `${stdout}${stderr}`.trim();
      if (!err) return resolve(out);
      if (err.code === 'ENOENT') return reject(new UserError('adb was not found on the computer. See step 2 of the README.'));
      if (/unauthorized/.test(out)) return reject(new UserError('Look at your TV and choose "Always allow", then try again.'));
      reject(new Error(out || 'The Fire Stick did not answer.'));
    });
  });
}

const target = () => `${config.ip}:5555`;

async function connect() {
  if (!config.ip) throw new UserError('Enter your Fire Stick\'s IP address first.');
  // adb connect can exit 0 even when it fails, so read the device state instead.
  const out = await adb(['connect', target()]);
  const line = (await adb(['devices'])).split(/\r?\n/).find((l) => l.split(/\s+/)[0] === target());
  const state = line && line.split(/\s+/)[1];
  if (state === 'device') return;
  if (state === 'unauthorized' || /authenticate/.test(out)) {
    throw new UserError('Look at your TV and choose "Always allow", then try again.');
  }
  throw new UserError('Can\'t reach the Fire Stick. Check that it is on, its IP address is right, and ADB debugging is on.');
}

async function shell(command) {
  if (!config.ip) throw new UserError('Enter your Fire Stick\'s IP address first.');
  const args = ['-s', target(), 'shell', command];
  try {
    await adb(args);
  } catch (e) {
    if (e instanceof UserError) throw e;
    await connect(); // Fire Stick slept or changed network: reconnect once.
    await adb(args);
  }
}

// One command at a time keeps presses in order; the cap stops a backlog.
let queue = Promise.resolve();
let waiting = 0;
function enqueue(job) {
  if (waiting >= 8) throw new UserError('Slow down a little: the Fire Stick is catching up.');
  waiting++;
  const result = queue.then(job).finally(() => { waiting--; });
  queue = result.catch(() => {});
  return result;
}

const routes = {
  '/api/key': ({ key }) => {
    if (!Object.hasOwn(KEYS, key)) throw new UserError('Unknown button.');
    return enqueue(() => shell(`input keyevent ${KEYS[key]}`));
  },
  '/api/text': ({ text }) => {
    if (typeof text !== 'string' || !/^[\x20-\x7e]{1,200}$/.test(text)) {
      throw new UserError('Use plain letters, numbers and symbols, up to 200 characters.');
    }
    // `input` turns %s into a space; single quotes stop the device shell reading anything else.
    const quoted = text.replace(/ /g, '%s').replace(/'/g, `'\\''`);
    return enqueue(() => shell(`input text '${quoted}'`));
  },
  '/api/connect': ({ ip }) => {
    if (ip !== undefined) {
      if (typeof ip !== 'string' || !net.isIPv4(ip)) throw new UserError('That should look like 192.168.1.50');
      config.ip = ip;
      save();
    }
    return enqueue(connect);
  },
};

function readBody(req) {
  return new Promise((resolve, reject) => {
    let body = '';
    req.on('data', (c) => {
      body += c;
      if (body.length > 4096) { reject(new UserError('Request too large.')); req.destroy(); }
    });
    req.on('end', () => {
      try {
        const v = JSON.parse(body || '{}');
        if (!v || typeof v !== 'object') throw 0;
        resolve(v);
      } catch { reject(new UserError('Bad request.')); }
    });
    req.on('error', reject);
  });
}

function send(res, code, data) {
  res.writeHead(code, { 'Content-Type': 'application/json' });
  res.end(JSON.stringify(data));
}

const server = http.createServer(async (req, res) => {
  if (req.method === 'GET' && req.url.split('?')[0] === '/') {
    res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store' });
    return res.end(PAGE);
  }
  const route = req.method === 'POST' && Object.hasOwn(routes, req.url) && routes[req.url];
  if (!route) return send(res, 404, { error: 'Not found.' });
  if (req.headers['x-remote-token'] !== config.token) {
    return send(res, 401, { error: 'Open the full link shown on the computer.' });
  }
  try {
    await route(await readBody(req));
    send(res, 200, { ok: true, ip: config.ip });
  } catch (e) {
    send(res, e instanceof UserError ? 400 : 502, { error: e.message, ip: config.ip });
  }
});

server.listen(PORT, () => {
  const ips = Object.values(os.networkInterfaces()).flat().filter((a) => a.family === 'IPv4' && !a.internal);
  console.log('\nFire Stick remote is running. On your phone (same Wi-Fi), open:\n');
  for (const a of ips) console.log(`  http://${a.address}:${PORT}/#${config.token}`);
  console.log('\nKeep this window open. The link is private: anyone on your Wi-Fi with it can control the TV.\n');
});
