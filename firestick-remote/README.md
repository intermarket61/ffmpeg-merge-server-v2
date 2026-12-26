# Fire Stick phone remote

A remote for your Fire Stick that opens in your phone's browser. No ads, no account, and nothing leaves your Wi-Fi.
A computer at home runs it and passes your button presses to the Fire Stick.

It removes ads from the *remote*, not from shows in streaming apps.

## Set up (once)

1. **Fire Stick:** open Settings > My Fire TV > About and press OK on your device's name 7 times. Go back, open
   Developer options and turn on **ADB debugging**. Then in About > Network, note the **IP address**.
   (Menu names vary a little between models.)
2. **Computer:** install [Node.js](https://nodejs.org) 18 or newer. Download Google's
   [Platform Tools](https://developer.android.com/tools/releases/platform-tools), unzip it, and put the
   `platform-tools` folder inside this folder.
3. **Start it** in a terminal opened in this folder:

   ```bash
   node server.js
   ```

4. **Phone:** on the same Wi-Fi, open the link it prints. Enter the Fire Stick's IP address and tap Connect.
   When the TV asks, choose **Always allow**, then tap Connect again.
5. Add the page to your phone's home screen so it opens like an app.

After that, just run `node server.js` whenever you want the remote.

## Good to know

- **Fire Sticks running Vega OS won't work** (for example the Fire TV Stick 4K Select). They don't support this kind of
  control. If About shows "Fire OS", you're fine.
- Volume, mute and power may not affect your TV: the original remote often sends those straight to the TV by infrared.
- Expect a short delay on each press.
- If the phone can't open the link, allow Node.js through the computer's firewall on private networks.
- If the Fire Stick's address changes, tap the sliders button and enter the new one.
- Keep the link private, never open port 8765 on your router, and turn ADB debugging off if you stop using this.
