# SLAQS Originals: website concept (Home, Collection, Product)

Static ecommerce concept for SLAQS Originals, built from the V4 website storyboard. The look and feel (friendly, shop-first, rounded cards and pill buttons) follows the Designed By Debz reference, in a black, cream and gold palette with a lot of red.

- `index.html` Home
- `collection.html` Collection (6 products, filter chips, working sort, fit FAQ)
- `product.html` Product page (The Signature Fit: gallery, sizes, quantity, add to cart, sticky bar, ratings and reviews)
- `gen.py` rebuilds the pages and `js/main.js` from `js_src/`: `python3 gen.py`
- Self-hosted fonts (Fredoka, DM Sans) in `fonts/`

## Notes
- Sample cart: add to cart, cart drawer with quantity and remove, saved in the browser only. There is no real checkout.
- Sizes, care, delivery and returns are marked "to be confirmed".
- Prices (GBP), ratings and reviews are sample placeholder values, labelled as such on the pages.
- Newsletter forms validate client-side only. Connect to the email platform / WooCommerce on build.
- Imagery is the V4 concept (AI) imagery, to be replaced with approved photography.


## Versions
- Root: V1, rounded shop-first look in black, cream, gold and red.
- `v2/`: the same layout in the earlier lighter SLAQS black, red and cream palette.
- `v3/`: dark editorial look (Bodoni Moda and Manrope, black, cream, gold).
