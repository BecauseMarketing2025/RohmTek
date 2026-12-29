# RohmTek product admin: setup and handoff

The admin page (`admin.html`) lets RohmTek add, edit, tag, reorder, hide and remove rental products. The list is stored in a Google Sheet, and a small script attached to that Sheet checks the password and passes the list to the website.

## Set it up once (about 10 minutes)

Do this in **RohmTek's Google account**, not an agency account. Then there is nothing to transfer later.

1. Go to Google Sheets and create a blank spreadsheet. Name it "RohmTek products".
2. Open **Extensions > Apps Script**. Delete what is there, paste in all of `Code.gs`, and save.
3. Go back to the Sheet and reload the page. A **RohmTek admin** menu appears next to Help.
4. Choose **RohmTek admin > 1. Set up this Sheet**. Google asks for permission the first time. The script can only open this one Sheet. Because it is your own script, Google may say it is not verified: choose Advanced, then continue.
5. Choose **RohmTek admin > 2. Set or change the password**. Use at least 12 characters and share it only through a password manager.
6. In Apps Script, choose **Deploy > New deployment > Web app**. Set **Execute as: Me** and **Who has access: Anyone**, then deploy.
7. Copy the web app address (it ends in `/exec`) into `docs/products-config.js`, between the quotes, and publish the website. The address is not a secret.
8. Open `admin.html`, sign in, and press **Save to website** once. The Sheet now holds the list.

"Anyone" lets website visitors load the product list. Changing it always needs the password. If "Anyone" is not offered, RohmTek's Google Workspace administrator has to allow it.

## Everyday use

- Open the page from the **Admin** link (lock icon) at the very top of the website.
- **Add, Edit, Hide, Remove** and the arrows change the list on your screen. Nothing reaches the website until **Save to website**.
- **Tags**: "New" and "Available for purchase" are ready to use, or type your own. Up to 3 per product.
- **Earlier versions** keeps the last 50 saves. Restore puts one back on the website right away.
- Five wrong passwords lock sign-in for 15 minutes. To unlock sooner: **RohmTek admin > Unlock sign-in** in the Sheet.
- If the password gets out or someone leaves, set a new one from the same menu. Everyone is signed out.
- Use the admin page rather than typing in the Sheet, so photos and formats stay correct.

## Hand it off

**If the Sheet is already in RohmTek's Google account:** give RohmTek the website files or repository, and have them set a new password. That is all.

**If it was made in another account:**

1. RohmTek opens the Sheet and chooses **File > Make a copy**. The script is copied with it.
2. In the copy, repeat steps 4 to 7 above. The password and the web app address do not carry over.
3. Check the website, then remove the old deployment (**Deploy > Manage deployments > Archive**).

The website can move to any host. Nothing in this setup depends on GitHub.

## Good to know

- The nine original instrument pages have longer copy, full specs and FAQs that are still edited in the website files. Tags, photos, the longer description and Hide do apply to them.
- New products get their own page automatically. Search engines are told not to list those pages, since they are built from the Sheet as they load.
- The instrument finder shows new products in its matching strip, but its final recommendations still come from the original nine.
- A first-time visitor can see the built-in list for a moment before the newest one loads. If Google cannot be reached, the site keeps showing the last list it had.
- After changing `Code.gs`, use **Deploy > Manage deployments > Edit > New version** so the address stays the same.
