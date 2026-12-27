# Reading a link or an IBAN

Judge the text of the address only. Never open the link. A clean-looking address does not mean safe: a new scam domain can look ordinary.

## Find the real site

1. If the link was written as `hxxp` or with `[.]`, read those as `http` and `.`.
2. Take the part after `//` and before the next `/`, `?` or `#`. If it has an `@`, only the part after the `@` counts, and that trick alone is 🔴.
3. Read from the right. The real site is the last two parts: `royalmail.com.parcel-fee.example` is `parcel-fee.example`.
4. Keep three parts for endings such as `co.uk`, `org.uk`, `gov.uk`, `com.au`, `com.br`, `com.tr`, `com.ua`, `co.in`, `co.za`, `co.nz`, `co.jp`, `web.id`, `my.id`, and other `com.xx` or `co.xx` endings.
5. On the open hosting services below, the owner is the part just before the service name: in `bank-help.pages.dev` it is `bank-help`, not Cloudflare.

## Strong signs: treat the link as an imitation (🔴)

- A known name on a site that is not its own: `secure-hsbc-login.com`, `royalmail.parcel-fee.example`, `netflix-billing.pages.dev`.
- A known name misspelled or with swapped characters: `paypa1`, `arnazon` (rn for m), `micros0ft`, `netfIix` (capital i for l), one letter missing, added or swapped.
- Letters from two alphabets in one name, or an address starting `xn--` that shows as a known name.
- A bare number instead of a name: `http://185.12.44.7/login`.
- A link that downloads a program: `.apk`, `.exe`, `.scr`, `.msi`, `.bat`, `.iso`, `.js`, `.vbs`, `.dmg`.

Everyday words that are also brands (apple, wise, booking, ups, amazon, telegram, adobe, steam, ledger, outlook, halifax) count only next to a word such as login, verify, secure, account, pay, refund, parcel, delivery, support or wallet. `applepie-recipes.com` is not an imitation.

The exact name on another ending (`dpd.fr`, `booking.ro`) may be a real country site: say it needs checking on the official site, and do not call it an imitation.

## Medium signs: at least 🟠 when the person is asked for anything

- **Shortened link**, which hides where it goes: bit.ly, tinyurl.com, t.co, goo.gl, ow.ly, is.gd, cutt.ly, rebrand.ly, rb.gy, shorturl.at, s.id, t.ly, tiny.cc, goo.su, clck.ru, vk.cc, lnkd.in, qrco.de, q-r.to, tr.ee, v.gd, or any two or three letter site followed by a short random code.
- **Open hosting**, where anyone can publish a page in minutes: pages.dev, workers.dev, vercel.app, netlify.app, github.io, gitlab.io, gitbook.io, blogspot.com, webflow.io, framer.app, wixsite.com, weebly.com, weeblysite.com, wordpress.com, web.app, firebaseapp.com, amplify.app, godaddysites.com, myshopify.com, glitch.me, replit.app, onrender.com, herokuapp.com, surge.sh, carrd.co, square.site, strikingly.com, tilda.ws, webnode.page, jimdosite.com, notion.site, sites.google.com, duckdns.org, systeme.io, azurewebsites.net, web.core.windows.net, s3.amazonaws.com, r2.dev, ngrok-free.app, trycloudflare.com, hf.space, lovable.app, translate.goog, fly.dev, edgeone.app. No passwords, codes or card details there.
- **A name made only of general words**, such as `secure-account-help.com` or `verify-case-portal.net`: it does not say who owns it.
- A machine's number inside the name, such as `vps-185-12-44-7.example`.
- A sign-in page stored as one file: `/login.html`, `/verify.htm`.
- A second address inside the link, after `?` or `=`.
- Five or more parts separated by dots, or an unusual port such as `:8080`.

## Weak signs: two together count as one medium sign

- Endings common on throwaway sites, though honest sites use them too: .top, .xyz, .icu, .click, .link, .shop, .online, .site, .live, .cfd, .sbs, .vip, .buzz, .cyou, .bond, .zip, .mov, .tk, .ml.
- `http://` without the s.
- Two or more hyphens in the name.
- A long string of digits or random letters in the name.
- A known name only after the slash: in `example-shop.com/paypal` the real site is `example-shop.com`.

## Real sites of names that are often imitated

Not a full list. A name that is missing here proves nothing.

- **Post and couriers:** royalmail.com, evri.com, parcelforce.com, dpd.co.uk, dpd.com, dpd.ro, dhl.com, dhl.co.uk, ups.com, usps.com, fedex.com, aramex.com, fancourier.ro, sameday.ro, cargus.ro, correos.es, laposte.fr, poste.it
- **Government:** UK sites, HMRC and DVLA included, end in gov.uk; anaf.ro, ghiseul.ro
- **Banks and money:** hsbc.co.uk, barclays.co.uk, lloydsbank.com, natwest.com, santander.co.uk, halifax.co.uk, tsb.co.uk, monzo.com, starlingbank.com, revolut.com, wise.com, paypal.com, klarna.com, bancatransilvania.ro, bcr.ro, brd.ro, raiffeisen.ro, unicredit.ro, maib.md, victoriabank.md, micb.md, wellsfargo.com, bankofamerica.com, americanexpress.com, citi.com, bbva.com, caixabank.es, intesasanpaolo.com, dkb.de, sparkasse.de
- **Crypto:** coinbase.com, binance.com, kraken.com, metamask.io, trustwallet.com, ledger.com, trezor.io, uniswap.org, opensea.io
- **Shops and services:** amazon.com, amazon.co.uk, ebay.com, ebay.co.uk, olx.ro, emag.ro, vinted.co.uk, vinted.ro, booking.com, airbnb.com, netflix.com, spotify.com, roblox.com, steampowered.com, steamcommunity.com, fiverr.com, hidroelectrica.ro
- **Accounts and messages:** google.com, apple.com, icloud.com, microsoft.com, microsoftonline.com, live.com, office.com, facebook.com, instagram.com, whatsapp.com, telegram.org, linkedin.com, docusign.com, docusign.net, dropbox.com, wetransfer.com, adobe.com

## IBAN

Count the characters without spaces. The first two letters are the country, then two digits. Usual lengths: GB 22, RO 24, MD 24, UA 29, IE 22, DE 22, FR 27, ES 24, IT 27, PT 25, NL 18, BE 16, AT 20, PL 28, BG 22, HU 28, GR 27, LT 20, CH 21, TR 26.

A wrong length or layout means a typing mistake or an invented number. Do not claim to have verified the check digits. A right length says nothing about who owns the account: confirm new bank details by phone, on a number the person already had. Do not repeat the full IBAN in the answer.
