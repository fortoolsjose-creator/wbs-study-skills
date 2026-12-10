# Yardi public website and product study

Date: 10 December 2026. Sources: Craft Anything's own visit to yardi.com (blocked by a bot check), search-engine copies of yardi.com pages, Yardi's Breeze site via search excerpts, and independent reviews (Buildium, Mocha, CFO Club, BC Solutions). Each claim is tagged **Observed** (seen directly), **Derived** (worked out from what was seen) or **Inferred** (judgment).

## 1. How the site is built

| Item | Finding | Basis |
|---|---|---|
| Bot protection / CDN | Cloudflare. An automated browser gets a "Just a moment..." page with a 403 status, and the page loads Cloudflare Turnstile (`challenges.cloudflare.com/turnstile`). | Observed (Craft Anything evidence `ev_f7b4061e…`) |
| CMS | WordPress. Assets are served from `/wp-content/client-mu-plugins/`. | Observed in page copies; CMS Derived |
| Hosting | WordPress VIP is likely: the `client-mu-plugins` folder is a naming pattern used by that host. | Inferred |
| Asset versioning | Icon SVGs carry `?ver=v1.69` to `v1.83`, so a custom theme or plugin is released in versions. | Observed / Derived |
| Analytics, tags, frameworks | Not determined. These need a real browser that passes the bot check. | Unknown |

## 2. Site structure and navigation

- **Main menu ("Explore Yardi products")** is organized by market: Multifamily, Commercial, Affordable Housing (including PHA, the public housing authorities), Senior Living, and sections that send visitors to Breeze Premier pages for manufactured housing and self-storage. *Observed*
- **Two platforms sit at the top:** "Choose from two innovative platforms… Yardi Voyager and Yardi Breeze". Voyager stays on yardi.com, and Breeze has its own site, yardibreeze.com. *Observed*
- **URL patterns:** `/market/<segment>/` for segment pages, `/suite/<name>/` for product bundles, `/product/<name>/` for single products, and `/blog/` for a very large blog with more than 266 pages. *Observed*
- The menu appears on every page, blog pages included, so every page is a starting point for exploring products. *Observed / Derived*

## 3. Product lineup by customer type

**Core platforms**
- **Yardi Voyager** is the enterprise cloud ERP: accounting, leasing, operations and reporting run on one database. It comes in Residential and Commercial editions, and Voyager 8 is the current major version. It suits portfolios of roughly 500+ units, and setup takes 4–16+ weeks. *Observed (Yardi) + reviews*
- **Yardi Breeze / Breeze Premier** serves smaller operators. Breeze covers fewer than about 300 units, and Premier covers about 100–800 units. *Reviews*

**Suites shown in the menu:** Voyager Suite, RentCafe, CommercialCafe Suite, Elevate Suite for Commercial, Procure to Pay Suite, Energy Suite, Aspire (training), Investment Suite. *Observed*

| Customer type | Main products |
|---|---|
| Multifamily | Voyager Residential; RentCafe (marketing site, renter portal and payments, which post straight to Voyager's ledger); Elevate for Multifamily (Asset IQ, Forecast IQ, Revenue IQ) |
| Commercial | Voyager Commercial; CommercialCafe tenant portal; Elevate for Commercial (Deal, Facility, Construction, Floorplan, Forecast and Marketing Manager); Commercial Research |
| Affordable housing / PHA | Voyager Residential affordable modules and voucher programs; Breeze Premier Affordable |
| Senior living | Voyager Senior Housing, Senior IQ, Care Suite (EHR and eMAR, i.e. electronic health and medication records), RentCafe Senior Living Portal, Senior CRM |
| Small portfolios, HOA, manufactured housing, self-storage | Yardi Breeze / Breeze Premier |
| Across all types | Procure to Pay, Energy, Investment Suite, Aspire |

## 4. Calls to action and the path to a demo

- **Voyager and the enterprise suites:** no public prices. Visitors are led to segment pages, then suite pages, then demo or contact requests handled by sales. *Inferred (no prices appear in any page copy; the exact form fields could not be seen)*
- **Breeze:** a self-serve path with published prices, which is very different from Voyager. *Observed (yardibreeze.com, reviews)*
  - Breeze: $1/unit/month residential (minimum $100), $2/unit commercial (minimum $200), billed monthly
  - Breeze Premier: minimum $400/month and annual billing. Sources disagree on the rates: $1–2/unit residential, $3/unit affordable, $4/unit commercial.
  - Setup, training and support are free.
- Calls to action on the home page read "Explore multifamily solutions", "Explore senior living solutions" and "Check out Yardi Breeze Premier". *Observed*

## Still unknown
- Analytics, tag manager, consent tool, marketing-automation and form vendor
- The demo form's fields and its exact steps
- Front-end JavaScript frameworks

Finding these needs a real browser on a personal computer, such as the Craft Anything desktop app on a Mac or PC. The project handoff is in `yardi.cany/`.
