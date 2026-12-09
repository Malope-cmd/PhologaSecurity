# Phologa Security Service website: handover notes

## What is here
- `site/` is the finished website (Home, Services, Training, Branches, Contact). Open `site/index.html` to view it.
- `build/build.py` holds the text, prices and contact details. Change them there and run `python3 build.py` from the `build` folder. This overwrites the HTML pages, so either edit the script or edit the HTML, not both.

## Publishing
1. Upload everything inside `site/` to the domain's web root (usually `public_html`).
2. info@phologasecurity.co.za uses the same domain. If you move hosting or change DNS, keep the mail (MX) records.
3. Open the live site on a phone and send one test message through each form.

The forms need no server. They open WhatsApp or the visitor's email app with the message filled in.

## Confirm with the client before going live
Required by the PSIRA advertising regulations of 2003, regulation 5(1)(m) and (n) (check for later amendments):
- [ ] PSIRA registration number
- [ ] Postal address
- [ ] Named executive contact person
- [ ] Fax number, if they have one (the regulation lists it)

Source: https://www.gov.za/sites/default/files/gcis_document/201409/251210.pdf

Facts to check:
- [ ] Is the name "Security Service" (logo) or "Security Services" (Facebook)? The site uses the logo's.
- [ ] Is 082 299 3224 on WhatsApp?
- [ ] Full Johannesburg address (the flyer photo was cut off) and both map locations.
- [ ] Course prices are still current, and which accreditation backs "Accredited courses" (from the flyer).
- [ ] Operating hours. The site does not claim 24/7.

Wording and pictures:
- [ ] Approve the service descriptions, bullet points, "Why choose Phologa", the three steps and the course descriptions. These were drafted for this site, not supplied by the company.
- [ ] Replace the officer photo. It is cropped from a photo of the flyer, so it is soft. Get an original, ideally of their own officers, with permission to use it.

## Design references
- northernsecurity.co.za: its design could not be viewed while building, so the layout is NOT a copy of it. Compare with screenshots.
- preensecurity.co.za (from its page text): top contact bar, service icons, who-we-protect band, why choose us, chat button.
- "maeamos.co.za" was read as maemos.co.za (Maemo Security): short company intro and service tiles.

Font: Poppins, SIL Open Font License.
