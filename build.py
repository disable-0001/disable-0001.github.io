"""python build.py: writes index.html, sitemap.xml and robots.txt."""
import html,re,urllib.request
B="https://disable-0001.github.io/"; G="https://github.com/disable-0001/"
PAGES=["barcode-lookup-api-comparison","barcode-validator","ebay-sold-prices-api","real-discount-checker","sneaker-price-api","sneaker-price-data","sneaker-resale-data","sneaker-box-label-reader","sneaker-listing-text","sneaker-marketplace-fees","sneaker-size-charts","tiendas-zapatillas-envio-devoluciones","trading-card-fees","vinted-fee-calculator"]
S=[("Tools for people who buy sneakers","HYPEIBIZA","https://hypeibiza.com/en",[
 (B+"sneaker-size-charts/","Sneaker size converter","Pick a pair that fits you and see the same size at 15 brands. English, Spanish, French, German, Italian, Portuguese, Dutch, Polish."),
 (B+"real-discount-checker/","Real discount calculator","Compares a sale price with the earlier prices of the same product. English, Spanish, Portuguese, French, German, Italian, Dutch."),
 (B+"tiendas-zapatillas-envio-devoluciones/","Gastos de envío de 71 tiendas de zapatillas","Delivery and returns at Spanish sneaker shops, with pages for the Canary and Balearic Islands. In Spanish."),
 (B+"tiendas-zapatillas-envio-devoluciones/en/","Delivery costs of 71 sneaker shops in Spain","With pages for the Canary Islands and for Mallorca, Ibiza and Menorca. In English."),
 (B+"sneaker-price-data/","Wait or buy now?","How often the prices of a brand or model fall after 30 and 90 days. English, Spanish, French, German."),
 (B+"sneaker-price-data/launch-price/","Launch price by model","The US list price of 56 models in 2019 and in 2025, with the change in euros. English, Spanish, French, German."),
 (B+"sneaker-price-data/cheapest-shop/","Which sneaker shop is the cheapest?","How often each shop has the lowest price for the same product. English, Spanish, French, German."),
 (G+"sneaker-price-data","Sneaker price data","The open tables of the HYPEIBIZA price studies, as CSV."),
 (G+"hypeibiza-mcp","HYPEIBIZA MCP server","Sneaker prices, offers and size conversion for AI assistants.")]),
("Tools for people who sell sneakers","RestocksAIO","https://restock.gg/",[
 (B+"sneaker-marketplace-fees/","StockX, GOAT, eBay or WeTheNew: payout calculator","Shows what a seller keeps on each site, for seven countries. English, German, French, Spanish, Italian, Dutch."),
 (B+"trading-card-fees/","Trading card fees","What a card seller keeps on Cardmarket, CardTrader, TCGplayer and eBay. English, German, French, Spanish, Italian, Dutch, Polish, Portuguese."),
 (B+"sneaker-listing-text/","Sneaker listing text generator","A title and a description for Vinted, Wallapop or eBay in eight languages. English, German, French, Spanish, Italian, Dutch, Polish, Portuguese."),
 (B+"vinted-fee-calculator/","Vinted fee calculator","The total of the buyer and the item price for a total offer, in 26 countries. English, French, German, Italian, Spanish, Dutch, Polish, Portuguese."),
 (G+"reseller-inventory-tracker","Inventory and profit spreadsheet","A free tracker for Google Sheets and Excel in six languages."),
 (G+"vat-margin-scheme-calculator","VAT margin scheme calculator","A script and a spreadsheet for the EU margin scheme in seven languages.")]),
("Tools for barcodes and prices","Barcodes.gg","https://barcodes.gg/",[
 (B+"sneaker-box-label-reader/","What does the barcode on a shoe box mean?","Reads the barcode, style code, size and country of a label. English, German, French, Spanish, Italian, Portuguese, Dutch, Polish, Indonesian."),
 (B+"sneaker-resale-data/","Do these sneakers resell above retail?","StockX asks against the retail price by brand, model and size. English, German, French, Spanish, Italian, Dutch."),
 (G+"barcode-lookup-google-sheets","Barcode lookup in Google Sheets","A spreadsheet template that fills in the product of each barcode."),
 (B+"barcode-lookup-api-comparison/","Barcode lookup API comparison","Price and free limits of six APIs that turn a UPC or EAN into a product. English, German, Spanish, French."),
 (B+"barcode-validator/","Repair barcodes that Excel changed","Puts lost zeros back in a column of UPC, EAN or GTIN codes and checks each one. English, German, Spanish, French, Italian, Dutch, Polish, Portuguese."),
 (G+"barcodes-gg-mcp","Barcodes.gg MCP server","Sneaker barcode and style code lookup for AI assistants."),
 (G+"stockx-goat-price-compare","StockX and GOAT price comparison","Asks per size from both sites in one script."),
 (G+"ebay-sold-prices-mcp-server","eBay sold prices MCP server","Sold listings of 16 eBay sites for AI assistants."),
 (B+"sneaker-price-api/","Sneaker price API cost calculator","Monthly plans of five APIs with StockX and GOAT prices for your number of sneakers. English, Spanish, German, French."),
 (B+"ebay-sold-prices-api/","How to get eBay sold prices with an API","Compares the routes and builds the request in curl, Python and JavaScript. English, German, French, Spanish, Italian."),
 (G+"sneaker-resale-data","Sneaker resale data","An open catalogue of 13,048 style codes.")])]
e=html.escape
body="".join(f'<h2>{e(t)}</h2>\n<p>Made by <a href="{u}">{n}</a>.</p>\n<ul>'+"".join(f'<li><a href="{l}">{e(a)}</a><br>{e(d)}</li>' for l,a,d in x)+"</ul>\n" for t,n,u,x in S)
D="Free sneaker tools and open data: size converter, real discount calculator, payout calculator, box label reader, spreadsheets and MCP servers."
open("index.html","w",encoding="utf-8",newline="\n").write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Free sneaker tools and open data</title>
<meta name="description" content="{D}">
<link rel="canonical" href="{B}">
<link rel="stylesheet" href="style.css">
</head>
<body>
<main>
<h1>Free sneaker tools and open data</h1>
<p>Reactive Systems SL makes HYPEIBIZA, RestocksAIO and Barcodes.gg. These tools are free, need no account and run in your browser or on your computer. The code and the data are on <a href="https://github.com/disable-0001">GitHub</a>.</p>
{body}</main>
</body>
</html>
''')
urls=[B]+[u for p in PAGES for u in re.findall("<loc>(.*?)</loc>",urllib.request.urlopen(f"{B}{p}/sitemap.xml").read().decode())]
open("sitemap.xml","w",newline="\n").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{u}</loc></url>\n" for u in urls)+"</urlset>\n")
open("robots.txt","w",newline="\n").write(f"User-agent: *\nAllow: /\n\nSitemap: {B}sitemap.xml\n")
print(len(urls))
