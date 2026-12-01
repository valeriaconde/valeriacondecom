---
name: wish
description: Add a gift to a wish list on valeriaconde.com from a product link. Use when Valeria gives a URL plus a person's name (and maybe a caption), e.g. "/wish <url> Oscar quiero dos", or says "add this to X's wish list". Covers her own list at /presents and everyone's lists on /intercambio.
argument-hint: <url> <name> [caption]
---

# Add a gift to a wish list

Arguments: `$ARGUMENTS`, read as **url**, then **name**, then an optional **caption** (everything after the name, word for word).
If the url or name is missing, ask for it. Screenshots instead of a url are fine: find the product from them.

## 1. Pick the list

- **Valeria's own list** (name is me, my, mine, Valeria, vale): `src/data/presents.ts`, array `presents`.
  Photos go in `src/assets/presents/`. Entries: `title` (English, like "Brand Product in Color"), `url`, `image`, `price` ("$175", the store's price for the variant the link selects), `note` = the caption.
- **Anyone else**: `src/data/secretSanta.ts`, array `wishLists`, matching `name` (Elias, Marisol, Diego, Oscar, Antonella, Alessia, Bertha, Luis).
  Photos go in `src/assets/intercambio/` named `<person>-<product>.jpg` (lowercase). Entries: `title`, `url`, `image`, `note` = the caption. No price field.
  If the name isn't in the list, ask before adding a new person.

Add the gift **at the end of that person's gifts** unless Valeria says where.

## 2. Find out what the link is

Run the helper. It tries Shopify's product JSON first, then the page's preview tags. For Facebook links it also prints the ad's "Shop now" target and saves the video.

```sh
D=<scratchpad>/wish-<slug>; mkdir -p "$D"
python3 -I .claude/skills/wish/product_info.py '<url>' "$D"
```

- **Shopify** (`/products/...`): it marks the variant the `?variant=` link selects. Use that variant's price and photo. Write the size/color into the title (presents) and say which one in the reply.
- **Social posts** (Facebook share/reel, Instagram, TikTok): the gift is the product in the post. Name it from the ad text or the shop it links out to. **Keep the url Valeria sent** (minus tracking like `?mibextid=`, `fbclid`, `gclid`, `gad_*`, `utm_*`), and give the store link in the reply. If the post compares several products, the "Shop now" target tells which one; say so and ask Valeria to confirm.
  - TikTok: `https://www.tiktok.com/oembed?url=<url>` works, and the video page's `__UNIVERSAL_DATA_FOR_REHYDRATION__` JSON lists the TikTok Shop product (`anchors` → `extra` → title, `img_url`).
- Clean the url the same way for stores (drop ad tracking, keep `?variant=`).

**Blocked sites**: when a store answers 403, a Cloudflare check, or "rate limited", don't retry it or try to get around it. Use search (`WebSearch`) to find the exact product page and price, and get the photo another way (below). Farfetch, Pandora, Dior, StockX, Reuzel and many others block us.

## 3. Get a photo

Want: the product alone, centered, on a plain background, no text, no logos of the seller, no people. Look at every candidate before choosing (make a contact sheet with `sharp`, then Read it).

Where to look, in order:
1. The store's photos (Shopify JSON, `og:image`, image URLs in the page). Shopify CDN takes `&width=900`.
2. The brand's own image CDN (e.g. `media.crocs.com/images/t_pdphero/f_jpg/products/<style>_<color>_ALT100/crocs.jpg`), or another store's page that isn't blocked (`og:image` via the helper).
3. Frames from the post's video. Save frames with AVFoundation (Swift, no ffmpeg on this Mac), then crop the product.
4. A crop of Valeria's screenshot, if she sent one and the file is on disk.

Process with sharp from the project (`node -e "require('sharp')(…)"`, run in the repo root): flatten PNGs onto white, crop to a square around the product (remove ad text and seller badges), save as `.jpg` quality ~88, 600–1000px. Read the final image to check it.

If no clean photo exists, say so. Without `image`, the intercambio square shows the store's hostname instead (e.g. "mx" for mx.pandora.net), which looks broken.

## 4. Write it and check

Edit the data file with a short Python script that asserts the anchor text occurs exactly once (the files have many look-alike blocks). Keep the file's formatting: 2-space indent, single quotes, trailing commas.

```ts
      {
        title: 'Xerjoff Naxos Eau de Parfum, 100 ml (tester)',
        url: 'https://fragrance-nevaeh.com/products/naxos?variant=67923256672563',
        image: 'diego-xerjoff-naxos.jpg',
        note: '100 ml, tester',
      },
```

Then `npm run build` and grep `dist/intercambio/index.html` (or `dist/presents/index.html` and `dist/es/presents/index.html`) for the url to confirm it renders.

## Rules

- **Caption**: only what Valeria gives, exactly as written. With no caption, leave `note` out. Exception: when the link selects a size or variant that the gift-giver has to get right (size 8, 100 ml tester), you may add it as the note, and say you did.
- Don't commit or push. Valeria commits herself.
- Don't write Spanish text Valeria didn't give, apart from product names that are already Spanish on the store.
- Never put Valeria's email on the site.
- Moving gifts ("put it after the baggu"): cut the whole `{ … },` block and paste it before/after the named item's block; there can be several items from one brand, so name the one you used.

## Reply

A short note: what the gift is, which list and where it went, the link used, the price/variant, where the photo came from, and anything Valeria should check (a guessed product, a blocked store, a missing photo). Mention it's not committed.
