# Europe Lift-Served MTB Parks

**278 parks · 18 countries · Andorra, Austria, Bulgaria, Czechia, Finland, France, Germany, Hungary, Italy, Norway, Poland, Romania, Slovakia, Slovenia, Spain, Sweden, Switzerland, United Kingdom**
Part of [postmillenniumrenaissance.com](https://postmillenniumrenaissance.com)

Last update: 23 December 2026 (the 36 Swedish, Norwegian and Finnish cards researched again and rewritten, see "Parks by country"). Earlier the same day (the 26 German cards got fuller notes with city distances, lifts, riders, nearby makers and local history, each claim with a source; Lac Blanc and La Bresse now say they are on the Alsace and Lorraine sides of the Vosges). Earlier the same day (all 140 partly verified cards re-checked against their sources; 24 moved to verified, figures and dead links corrected). Earlier the same day (Base camp tab, compare, descent stack, printable trip sheet, Badge menu and card sort, Stats rows that open cards, and a label on every vertical saying what it measures; the Mountain View button removed; the Mountain tab now has eight styles in an icon grid, five of them new. Earlier the same day, tab and home-screen icons added; the footer's "Last checked" date now follows the newest card check by itself). Before that, on 22 December 2026 (Nesfjellet Bike Park, Høgevarde Trail Centre and Skeikampen Bike Park added in Norway and Bike Park Drozdovo in Slovakia, from the open easyLOOP pins; Vassfjellet and the Romanian pins stay set aside, see "Set aside"). Before that, on 21 December 2026 (Romania added, with eight lift-served parks; see "Parks by country" and "Set aside". Earlier the same day, five parks added from the rest of the easyLOOP system's bike park map: OD Trails, Sappee, Amiata, The Lecht 2090 and Bike Park Opálená; see "Set aside"). Earlier, on 16 December 2026, nine parks were added from Magic Pass's summer destination list (see "Lift passes"). Every park re-checked country by country, and the code made ready for more languages (English is still the only one). First edition 12 December 2026, with Spain, the United Kingdom, Bulgaria and Hungary added the same day.

## What this tool does

A single-file interactive guide to mountain bike parks in Europe where a lift carries your bike up. It is built from the [New Zealand guide](https://github.com/postmillennium-MTB/kiwi), itself built from the [Canada lift-served parks guide](https://github.com/postmillennium-MTB/Canada-mtb-parks), and shares their layout, themes and much of their code (see Sister guides below).

- Country-by-country park cards: vertical, trails, lift, badges, and a data line showing how well each card's figures are verified, what couldn't be confirmed, when it was last checked and the sources behind it
- Map of Europe with country-coloured park pins and shaded terrain, built into the file (no tile server)
- **Stats** view: rank the parks by vertical drop or trail distance, or filter by badge (World Cup venues, lift passes, drag lifts…). A **Measured as** menu shows one kind of vertical at a time (see What each vertical measures, below), and tapping a row opens that park's card. On phones each park's name gets its own line, so long names wrap instead of being cut.
- **Base camp** view (added 23 December 2026): pick a park to stay near and a circle of 20, 40, 60 or 100 km. It lists every other park inside the circle, nearest first, with the lift passes they take, and **Show on map** draws the circle on the map. Below that it suggests the busiest base camps, the parks with the most others in the circle. Each card's **Parks nearby** link opens it for that park. Distances are straight lines between the approximate pins, and the tab says so. The lift-pass and Badge menus narrow the parks counted; search and the country menu don't, because a good base camp often sits near a border.
- **Mountain** view, eight styles picked from an icon grid (two rows of four, Jon's choice on 23 December 2026) and remembered on the device:
  - **Spike map** (default): a tilted map with a spike rising from each park, spike height = vertical drop. Alps close-up or all of Europe, with a tilt slider. Zoom with a pinch, the + and − buttons or Ctrl + scroll; once zoomed, drag to move around. Zoomed in, the spikes keep their size and spread apart, so a crowded cluster can be told apart.
  - **Summit crown**: a ring of peaks, one per park, grouped by country from west to east, or sorted tallest first.
  - **Classic**: pick parks and see their vertical drop as a skyline (the shared peak chart, same as the Canada, USA and New Zealand guides). Under the skyline, the **Descent stack** (Europe only, 23 December 2026) adds up the picked parks' verticals, times 1 to 10 laps, beside the Eiffel Tower, Burj Khalifa, Ben Nevis, Mont Blanc and Everest. It notes that parks measure vertical in different ways.
  - **Ridgeline**: one ridge per country, north at the back and south at the front; each peak is a park, placed west to east. Scrolls sideways on phones.
  - **Country columns**: a dot per park in a column per country, ordered by the country's median, with a bar at the median. Hollow dots are estimates.
  - **Country mosaic**: a tile per park sized by its vertical, grouped by country. It adds up figures that measure different things, and says so.
  - **Steepness fan** (Europe only): each trail as a line from its length and drop, so the angle shows its average gradient (height stretched five times). Only parks whose card gives one trail's length and drop appear (`trailRunKm`, 133 parks). Where the card's vertical measures a lift or a whole area, a separate trail can feed the fan (`trailDropM`, `trailName`) while the card keeps its vertical.
  - **Altitude columns** (Europe only): a bar per bike lift from its bottom to its top station. Only parks whose card gives both station heights (`liftBaseM`, `liftTopM`, 132 parks) appear.
  Every style but Classic follows the search, country, lift-pass and Badge filters, and draws every park on one shared scale. The icon grid and the first six styles are the same code in all four PMR park guides; only the `MV` settings object above it differs. Steepness fan and Altitude columns are Europe's own (`EUROPE'S OWN TWO STYLES` in the script) and join the grid through `MV.more`.
- "Other bike parks:" row under the title, with flag links to the USA, Canada and New Zealand guides
- A small country badge in the bottom right corner of each park card. Sixteen countries show their official coat of arms, at Jon's request (Romania's added on 21 December 2026); France and Italy keep their national flags. The arms come from Wikimedia Commons, trimmed and stored as small WebP images inside the `FLAGS` object (just above `PROVINCES`), shown 36 px tall. Versions used: Germany's federal eagle, Hungary's arms since 1990, Czechia's greater arms, Sweden's lesser arms, the UK's royal arms (St Edward's Crown) and Spain's arms with the pillars; Romania's is its current arms, with the crown restored in 2016. Austria's black eagle has a faint light outline so it shows on the dark themes. To go back to a flag for a country, replace its entry with an inline SVG flag and drop `crest:true`.
- Picking a park in the Mountain tab's mosaic shows its country's crest (France and Italy: flag) on the card under the chart.
- Metric / Imperial / Both units, search (accent-insensitive: "chatel" finds Châtel), country filter, share button
- **Card buttons**: a heart to save the park to Favorites (kept in this browser only), share (copies a link that opens the guide at that park's card, `#park=<slug>`), copy (copies the park's name, town, country, vertical and trails, with the link) and **compare**. Once a park is saved, a **Favorites** button appears beside the filters and shows only the saved parks, and a **Print trip sheet** button prints the favorites in nearest-next order (starting from the westernmost) with each leg's straight-line distance, the website written out and the coordinates.
- **Compare** (23 December 2026): the compare button adds a park to a tray along the bottom of the screen, up to four. **Compare** opens a table of the parks side by side (country, town, vertical and what it measures, trails, trail distance, lift, badges, data tier, website) with the highest vertical and trail distance marked ▲ and bold, and the straight-line distance between every pair.
- **Badge menu and card sort** beside the country and lift-pass menus: show only parks with one badge, or **No drag lifts** (leaves out the Surface Lift and easyLOOP parks); sort the cards inside each country by biggest vertical, most trail km or name. The Badge menu narrows the map pins, Stats, Base camp and the Mountain view too.
- **Story bar and mini Mountain card** (a trial, December 2026): "The story so far" takes the left half of its row (stacked on phones). The right half is a small preview that fades through all eight Mountain styles in the grid's order, 5 seconds each (`MINI_MV.holdMs`), starting with a Spike map of the Alps. Tapping it opens the Mountain tab in the style showing. It pauses while the pointer is over it and stays on the Spike map for readers who reduce motion. It has no border or backdrop, so each drawing sits directly on the page, without labels. Every preview is the real chart, drawn just before it is first shown; the Classic one shows the parks currently in the Classic skyline. Spike map and Summit crown leave out parks with a vertical above 1,400 m (`MINI_MV.maxVert`; mostly resort-wide lift figures) so the rest aren't dwarfed; the other previews and the Mountain tab use every park. The card lives outside the shared block (`MINI MOUNTAIN CARD` in the script); if it works well it can move into the shared block for all four guides.
- **Bike park of the day**, a small card at the top, in the left column above "The story so far" (beside the mini Mountain card), that shows one open park a day, picked from the reader's own date so everyone sees the same park on the same day; it works through every open park before repeating. A button opens that park's card in the list. The card starts collapsed, and its bar shimmers once every 7 seconds until it is opened (no shimmer for readers who set their device to reduce motion).
- **What counts?** under the map shows the one-sentence rule; the rest (shuttle uplift, how many times each country was researched, the UK note) opens under "More on what counts".
- **Country links:** `postmillenniumrenaissance.com/euro/#hungary` opens the guide filtered to that country, zoomed and scrolled to its parks. Use the country's English name in lower case with hyphens (`#czechia`, `#united-kingdom`) or its code (`#hu`); `#uk` and `#czech-republic` work too. Choosing a country in the menu puts its link in the address bar. The PMR page passes on only the part after `#`, so these links, the card links and `&lang=xx` all live there.
- **Lift-pass filter** next to the country filter: Gravity Card, Magic Pass or Portes du Soleil. It narrows the park cards, the map pins, Stats and the Mountain view to that pass's parks, and `?pass=gravitycard` (or `magic`, `pds`) opens the guide already filtered, for sharing
- Four colour schemes: Mont Blanc (light, the default), Matterhorn (blue), Dolomites (red-brown) and Black Forest (green)

Open `index.html` in any modern browser. No server, build step or install. For GitHub Pages: Settings → Pages → Deploy from a branch → `main` / root.

## Parks by country

| Country | Parks | ✓ Verified | ◐ Partly verified | ○ Draft | Research passes |
|---|---|---|---|---|---|
| Switzerland | 33 | 18 | 14 | 1 | three times |
| Germany | 26 | 16 | 10 | 0 | four times |
| Poland | 16 | 11 | 4 | 1 | four times |
| France | 52 | 30 | 22 | 0 | four times |
| Austria | 27 | 21 | 6 | 0 | three times |
| Italy | 31 | 20 | 9 | 2 | three times |
| Slovenia | 6 | 3 | 3 | 0 | three times |
| Norway | 10 | 7 | 3 | 0 | four times |
| Andorra | 1 | 1 | 0 | 0 | three times |
| Finland | 9 | 8 | 1 | 0 | three times |
| Czechia | 19 | 8 | 9 | 2 | three times |
| Slovakia | 8 | 6 | 2 | 0 | three times |
| Sweden | 17 | 2 | 15 | 0 | three times |
| Spain | 5 | 0 | 5 | 0 | three times |
| United Kingdom | 4 | 2 | 2 | 0 | three times |
| Bulgaria | 4 | 0 | 4 | 0 | three times |
| Hungary | 2 | 0 | 2 | 0 | three times |
| Romania | 8 | 1 | 4 | 3 | once |
| **Total** | **278** | **154** | **115** | **9** | |

Switzerland, Germany, Poland and France were researched first and checked twice before the 13 December review. The other thirteen countries had one research pass before it, so their lists are more likely to miss a smaller park (see "Not yet checked" below). The 13 December review re-checked the parks already listed; it did not search for new ones. Romania was added on 21 December 2026 after one research pass across the whole country (about 25 resorts and leads checked), so a smaller park may still be missing.

On 23 December 2026 the 33 Swiss cards were researched again and their notes rewritten in the author's voice: what makes each park different (its lifts and their history, the races it has hosted, riders and bike makers with a sourced link to it, how you get there). Every new fact has a source on the card, and figures the research showed to be wrong were corrected (for example Chur's lower lift is an aerial tramway, Zermatt's trail total had two trails' figures swapped, and the Gornergrat railway no longer carries bikes). Bike makers were only named where the maker's own site or a reliable source confirms the town: buyeuropeanbikes.com's town tags were wrong for several Swiss brands (it lists DT Swiss in Zurich and Swiss Side in Sierre; DT Swiss is in Biel and Swiss Side in Thalwil), so it was used as a lead only.

Later on 23 December 2026 the 36 Swedish, Norwegian and Finnish cards got the same treatment: researched again, notes rewritten in the author's voice, a source on the card for every new fact, and figures corrected where the research showed them wrong. The biggest corrections: Hafjell's upper bike lift (Moseterheisen) is a drag lift fitted with easyLOOP, not a chairlift; Branäs and Kungsberget now show what their bike lift climbs (119 m and 184 m) instead of the whole ski area's range; Hovden's operator says to bring your own bike; Bollekollen is privately owned, so its Community badge was removed; Laajis, Flottsbro and Gustavsbergsbacken gained the Surface Lift badge; and Åre (a downhill World Cup in the mid-1990s and the 1999 Worlds) and Hafjell (World Cups in 2012 and 2013) gained the World Cup and Worlds badges they had earned. Bike makers were named only where the town is confirmed elsewhere: Pole in Jyväskylä (for Laajis), Thule's founding site, factory and test centre in Hillerstorp (for Isaberg), Allebike in Alingsås (for Ale), Sweet Protection's Trysil roots and Öhlins and POC in greater Stockholm (for Flottsbro). buyeuropeanbikes.com's town tags were wrong again for some Nordic brands (it lists DBS in Asker, but DBS is in Sandnes, and Allebike in Målilla), so it was used as a lead only. Riders are called local only where a source says so (Robin Wallner at Åre, Ari Kurvinen at Ounasvaara); Mille Johnset's link to Hafjell and Drammen comes from her own interview, and Brage Vestavik is named at Trysil for the B-Rage line he designed, not as a local (he is from Mysen).

On 25 December 2026 the 26 German cards got the same treatment, and the riskiest claims on each were then checked a second time against their sources. The biggest corrections: Bodetal's trails add up to 10.7 km, not 7.6; Oberammergau has seven trails, not six; Osternohe was not 'built in 2014' (riders were discussing it in 2008); Treuchtlingen's easyLOOP lift is a re-used 1978 T-bar put up there in 2023/24, not a new one. Makers are named only where the town is confirmed: YT is in Hausen, next to Forchheim. Two parks both have a claim to be Germany's first, Geisskopf (1998/99, per the Mountain Bike Hall of Fame) and Todtnau (which dates itself to 1996); both cards say whose claim it is.

On 25 December 2026 the 27 Austrian cards got the same treatment, and the riskiest claims on each were then checked a second time against their sources. The biggest corrections: easyLOOP was missing at Petzen (the Quellenlift) and at the WEXL Trails in St. Corona, where the system was developed; both now carry the easyLOOP and Surface Lift badges. WEXL's lifts are named and its 17 trails counted from its 2025 map; Bike Park Zugspitze has about 6 km of trail, not 1.3; Peter Sagan is no longer called a local star at Lienz (Sagan is Slovakian); Crankworx Innsbruck is described as over (it ran from 2017 to 2024). Brandnertal, Kitzbühel-Kirchberg, Saalbach, Turracher Höhe, Petzen and WEXL gained the New badge for major trails or lifts opened in 2025 or 2026. Schneeberg's 370 m is now a published figure instead of an estimate.

On 25 December 2026 the 31 Italian cards got the same treatment, and the riskiest claims on each were then checked a second time against their sources. The biggest correction: Brenta Bike Park is now called the Doss Bike Area. Its lift company dropped the hardest tracks (the old park was marked closed for the summers of 2023 and 2025) and publishes no trail list for the new area, so the card shows no trail count or km and went from partly verified to draft. It is not badged Closed, because the operator says the area has reopened. Others: Val Gardena has six trails, not five; Madesimo's six trails and 10.3 km were found on its map; the Black Snake in Val di Sole made its debut at the 2008 World Championships, not a World Cup; and San Domenico's new gondola opened in December 2024.

On 25 December 2026 the 52 French cards got the same treatment (in English), and the riskiest claims on each were then checked a second time against their sources. The biggest corrections: the Bourg-Saint-Maurice – Arc 1600 funicular is confirmed as carrying bikes; the Megavalanche is 21 km, not about 30; Courchevel has five downhill trails on its 2026 map, not two; and Valberg has seven trails, not six. La Bresse (2009, 2011 and 2018), Méribel (2014), Val d'Isère (2012) and Vars (2001) gained the World Cup badge for downhill rounds they hosted, and Métabief the Worlds badge for 1993. No source shows the funiculars at Tignes, Val d'Isère or Les 2 Alpes carrying bikes, so none is listed as a bike lift.

On 31 December 2026 25 Czech and Polish cards got the same treatment (16 Czech, 9 Polish: the ones that read least like the author). The biggest corrections: TrailPark Plešivec opened in summer 2020, not 2026, so it lost its New badge; Klíny is by Litvínov, not Loučná pod Klínovcem, and its map pin moved about 5 km north to the sport complex; Stožek's Polish championships (July 2008) and Kopřivná's Rookies Cup rounds (2025 and 2026) are now confirmed by race reports. Špindlerův Mlýn's note now says the bike park is closed. Kouty and Koninki keep their older checked date because their own websites did not load.

Later on 31 December 2026 the last 10 flagged Czech and Polish cards followed: Ještěd, Špičák, Opálená, Mosorny Groń, Kurza Góra, Kotelnica, Kluszkowce, Góra Żar, Szczyrk and Czarna Góra. No figures changed. Góra Żar's note now leads with its funicular, and Opálená's easyLOOP badge has a second source (a newspaper report from the building phase). Kotelnica calls its dual slalom track Poland's first; its card says that is the resort's claim, since Czarna Góra lists one too. On two cards from the earlier batch, Sławomir Łukasik's home town was corrected to Wieliczka (Soszów) and one sentence was tidied (Kraličák).

The same evening 34 more cards followed, the weakest left in the other countries: all of Bulgaria's four and Romania's eight, seven Slovak, six Slovenian, four Spanish, two Scottish, and Síaréna (Hungary), Pal Arinsal (Andorra) and Monts Jura (France). No figures, badges or map pins changed. Two claims with no source went: Postăvarul as "Romania's biggest bike park" and Malinô Brdo as "one of Slovakia's main gravity destinations". Notes that now say easyLOOP by name: Vatra Dornei, Donovaly, Maribor, Kranjska Gora, Kope, The Lecht and (as a pin on the system's map only) Drozdovo. Still open: Donovaly's 240 m against a chairlift that rises 105 m and a coming trail listed at 440 m; where Kope's 210 m comes from; and whether Bansko's gondola carries bikes. Straja's Baloo trail shares its name with a captive bear at the resort that animal-welfare groups are campaigning to move, so the note leaves the bear out.

The last 54 cards flagged in the voice review came next, in twelve countries: fourteen Swiss, ten Swedish, nine German, five Norwegian, three Austrian, three French, three Italian, two Finnish, two Scottish, and Kubínska hoľa (Slovakia), Lillafüred (Hungary) and Manzaneda (Spain). Most already had sourced facts, so the work was shorter sentences and plainer words. Kubínska hoľa, Lillafüred, Manzaneda, Nevis Range and Cairngorm also got new sourced facts. No figures, badges or map pins changed. Three phrases went: Ulricehamn's "about 140 m of drop" (the card says 111 m), Ylläs as "Finland's biggest bike park" (one 2021 newspaper line) and Nevis Range as "the only gondola-served downhill trails in the UK" (the resort says only that it has the only mountain gondola). Still open: the verticals of Alta Badia (271 m is one trail; top to bottom is over 400 m), Hafjell (586 m is the gondola alone), Steinach (250 m against a lift that rises 151 m) and St. Andreasberg (180 m against lifts of 80 to 110 m), and the easyLOOP badges at Ulricehamn, Bollekollen, Albstadt, Olpe and Åre.

## Data source and confidence

Every park was checked on 12 December 2026, and all but three re-checked on 13 December 2026, against its own website where it could be loaded, then against race reports (UCI, Cyclingnews, MTB-News, BIKE), regional tourism sites and Trailforks where the park doesn't publish a figure. Each card names its sources and lists what couldn't be confirmed.

A source whose address stops working is replaced with a live one where one supports the same figures. Where none does, it stays on the card marked "link no longer works", and the card says what could not be re-checked. The source and trail-map addresses found dead in December 2026 were handled this way.

On 23 December 2026 all 140 partly verified cards were re-checked. A card moved to verified (24 cards) where the park's or resort's own pages now show lift access and support its figures. Sentences added to cards that day are mostly average gradients worked out from published drop and length. 127 of the 140 were re-dated; 13 keep their older date because their own website did not load (Klínovec, Valloire Galibier, Val Cenis, Rennsteig Steinach, Bardonecchia, Pontedilegno-Tonale, San Domenico, Cerler, Panticosa, Tracouet, Bieltrail, Valbirse and The Lecht 2090).

| Tier | Shown as | Meaning |
|---|---|---|
| `v` | ✓ Verified | The main figures on the card are from the park's own website; anything it doesn't publish is listed on the card as not yet confirmed |
| `m` | ◐ Partly verified | Some figures come from secondary sources or conflict between the park's own pages; the card says which |
| `l` | ○ Draft | The park exists and has a lift for bikes; figures still being researched |

- **Vertical** is shown where the park or its resort publishes one, or where lift station heights give a fair estimate (266 of 278 parks). A ~ marks an estimate (for example top minus base station heights from the lift company). In Sweden most parks publish no bike vertical, so six cards (five of the original 14, plus Bollekollen from freeride.com) show the ski area's elevation range as an estimate, and each card says so; Kungsberget and Branäs show their bike lift's rise from skiresort.com as an estimate, and Järvsö the drop of its Monica trail on Trailforks. On 24 December 2026 Lofsdalen, Sälen and Ramundberget changed from the ski area's range to their bike lift's rise (skiresort.com), SkiBikeHike Ulricehamn to the drop of its Simba trail on Trailforks, and Tahko in Finland to the Panorama chairlift's rise. Cerler, Panticosa, Síaréna (Eplény) and the Lillafüred chairlift show top minus base station heights as an estimate too. So do 9 of the 10 Czech parks that publish no vertical, from the lift station heights in lift-world.info, skiresort.com or the resort's own lift data; Monínec uses its Family Trail's 210 m drop, because no station heights were found. Bikepark Kareš has three drag lifts and no source says which carries bikes, so its 92 m assumes the longest. In Scotland, Nevis Range shows the 555 m drop of its World Cup downhill track. Glencoe and Cairngorm show estimates from Wikipedia's station heights: Glencoe's access chairlift (380 m to 720 m), and Cairngorm's funicular from its middle station, where bikes get off, to the base (765 m to 635 m). In Norway, Skimore Drammen shows its chairlift's 269 m rise from skiresort.com, and Hovden shows Mountain Forecast's 353 m bike park figure, both as estimates; Brattbakken shows its ski hill's 70 m range from freeride.com as an estimate; SkiGeilo and Skeikampen show their bike lift's rise from skiresort.com as an estimate. In Bulgaria, Borovets (Sitnyakovo Express, 439 m), Bansko (both gondola sections, 601 m) and Pamporovo (both chairlifts to Snezhanka, 356 m) show lift rises from skiresort.com as estimates; Bansko's figure assumes the trails run down to town, which no source confirms. Vitosha shows the 403 m drop of the Laleto downhill track from the 2026 European Championships briefing. Ounasvaara (Finland), Rogla and Soriška planina (Slovenia) show their chairlift's rise from skiresort.com as an estimate; Bikepark Oščadnica (Slovakia) shows the 337 m drop it publishes for its Enduro and Downhill Pro trails. TrailPark Plešivec (Czechia) shows the 291 m drop of its Jelena Extreme trail; Bílá, Říčky and Polevsko (Czechia) show their lift's rise from skiresort.com as an estimate; Funäsdalsberget (Sweden) shows the 316 m Leitner publishes for its gondola, and Sappee (Finland) its ski area's range from skiresort.com as an estimate. Les Karellis (France, from remontees-mecaniques.net), Iso-Syöte (Finland) and Koninki (Poland, both from skiresort.com) do too. Colbricon (Italy) shows the 360 m drop its lift company publishes for the Inventum trail. In Poland, Kasina shows the resort's 293 m for its full-height ski run off the same chairlift, Skolnity the resort's 205 m for its chairlift, and Kurza Góra an estimate of 64 m from skiresort.com, since the resort says only that its slopes drop more than 60 m. Parks without a figure show "—", sort last, and are left out of both skylines. Feet are converted from the published metres.
- On 15 December 2026, 46 more parks got a vertical after each figure in a pasted research list was checked against the park's, resort's or lift's own data: a published trail drop where there is one (for example Szczyrk, Malinô Brdo, Engelberg, Davos and Carosello 3000), and otherwise the bike lift's station heights as an estimate. About half the pasted figures did not match their sources and were replaced. Bike Park Bellwald uses the 433 m published for its Vast & Furious trail, Flowtrail Grächen's 358 m is the trail's high point minus its low point, Bikepark Innsbruck uses The Chainless One's 636 m, and Lenzerheide's 402 m is marked as an estimate because its map lists the line drops in one block. Fassa Bike Park and Bikepark Kálnica still show none: Fassa's own pages give drops that don't fit its stated altitude range, and no source says which Kálnica tow carries bikes.
- Later on 15 December 2026, 18 more parks got a vertical from a second research list, checked the same way. Seven figures held as given (for example Les Angles, Chamrousse, Les Arcs and Turracher Höhe); the rest were replaced, such as Leogang's 75 m practice lift by the 658 m Steinberg Line and Morzine Pleney's single trail by the Pleney gondola's 512 m rise. Bike Republic Sölden shows 806 m from one lift rather than its 1,313 m Long Line, which needs two lifts. Ischgl and Fassa still show none: Ischgl's Velill Trail (about 1,461 m) starts two lifts up, and no source says which Fassa lift reaches the start of its 608 m Infinity line.
- Later still on 15 December 2026, Trailforks' total vertical was checked for the 38 parks then blank, against each resort's bike-lift heights. The 19 that fit within those heights are shown as estimates naming Trailforks (for example Serre Chevalier and Petzen). The figures came in a pasted list, because Trailforks could not be opened from here, so each card asks readers to double-check it. Where the Trailforks figure was more than the lifts can reach (Val Cenis 2,996 m, Méribel 2,067 m and others), the card shows the main bike lift's station heights as an estimate instead, and Val di Sole shows the 1,261 m its tourism board publishes for the La Preda trail. Ischgl, WEXL Trails and Schöneben / Haideralm still show none.
- On 23 December 2026 the re-check changed some verticals: Fassa now shows the 710 m its own prices page gives for its longest line (replacing the Trailforks 1,067 m), Courchevel 1,390 m from the two altitudes on the 3 Vallées page (also replacing Trailforks), Morillon 485 m and Amiata 373 m for the first time, Elferbahnen 800 m, Schulenberg 165 m and Heumödern Trails 80 m.
- Where no other figure can be found, a park may show Trailforks' total vertical for its trail area as a last resort. Those cards mark it ~, name Trailforks as the source and ask readers to double-check it, because Trailforks measures the whole mapped trail network, not one lift ride.
- **Trail distance** is shown only where a park publishes it. Many Alpine resorts publish a network length for the whole region, shared with neighbours; those are left out rather than shown as the park's own.
- **Park pins are placed approximately.** Most pins in Austria, Italy, Norway, Finland, Czechia, Slovakia, Sweden, Spain, the United Kingdom, Bulgaria, Hungary and Romania sit on the village or resort centre, or on Trailforks' pin for the park, not the lift base. Switzerland, Germany, Poland and France pins were checked against official access pages, OpenStreetMap or Wikipedia where possible.
- Thirteen parks have no official website the check could load (Kesselmann Bike Park, Kouty Bike Park, FolgaRide Bike Park, Bike Park Stożek, Koninki Gravity Park, Bikepark Kálnica, Pamporovo Velo Park, the Vitosha Laleto downhill, the Lillafüred chairlift, Baqueira Beret, Cerler, Panticosa and Manzaneda). Their cards show no website button and rest on secondary sources. Two parks added on 21 December 2026 (The Lecht 2090 and Bike Park Opálená) also rest on secondary sources, because their own sites could not be read; each card says so. In Romania, Bike Resort Sinaia, Bikepark Azuga and Vatra Dornei Bike Park have no bike park page of their own that the check could find, so their cards rest on news reports and Trailforks.
- The guide never guesses a figure.

### What each vertical measures

Parks publish very different things as "vertical", so every figure carries a `vertKind`, shown in small type under it on the card and in Stats (23 December 2026). The classification came from each card's sources and notes.

| `vertKind` | Shown as | Meaning | Parks |
|---|---|---|---|
| `lift` | Lift rise | How far the bike lift climbs, bottom station to top | 98 |
| `trail` | One trail | Top to bottom of one trail, usually the park's longest | 72 |
| `pub` | As published | The figure the park or a source gives, without saying how it was measured | 58 |
| `area` | Whole area | Highest lift-served point to the lowest trail end, across the area | 20 |
| `tf` | Trailforks | Trailforks' figure for the park's trail area | 18 |

When adding or changing a vertical, set `vertKind` too; parks with no vertical have none. Where a card's sources give them, also set `trailRunKm` (the length of the one trail whose drop is the vertical, or, where the vertical measures a lift or an area, of a separate trail given in `trailDropM` and `trailName`) and `liftBaseM` / `liftTopM` (the bike lift's station heights); the Steepness fan and Altitude columns draw from them, and gain a park each time one is added.

## Lift passes

Three passes reach across parks and borders, and each has a badge:

| Badge | Parks here | Checked against |
|---|---|---|
| 🎟 Gravity Card | 38 | The 2027 list of 36 destinations on gravity-card.com's bike parks page (read 12 December 2026). Silvretta Bike Arena (Ischgl and Samnaun) and 3 Länder Enduro Trails (Nauders and Schöneben) are one destination each there but two entries here, one per country. Bike Beats Alta Badia took the card in 2026 but is not on the 2027 list, so it is no longer badged; Wurbauerkogel is badged though its lift was paused, since it returns to the card for 2027. Bike Park Krvavec (Slovenia) is not badged: its own page still says it joined the card in 2023, but it is not on the list (checked again 15 December 2026) |
| 🎟 Magic Pass | 18 | Magic Pass's own list of resorts with free bike transport on the lifts (read December 2026; the page carries no season year), plus its summer destination list filtered to "Mountain Bike" (28 destinations, read 16 December 2026). Vercorin and Beatenberg are on the first list only; Bernex, Les Habères, Monts Jura (all three sectors), Marbachegg, Blatten-Belalp, Valbirse, Saas-Fee, Domobianca and San Domenico were added from the second after their lifts and trails were checked. The filter lists any destination with bike infrastructure, so it is not the guide's test. Where a resort's page doesn't say the pass covers bike transport, the card says so |
| 🎟 Portes du Soleil | 6 | The Portes du Soleil's five listed bike parks: Les Gets, Morzine, Avoriaz, Châtel and Champéry – Les Crosets – Morgins |

French parks were checked on 15 December 2026. None is on the Gravity Card list. Of the French resorts on Magic Pass's bike transport list, Métabief, Bernex, Les Habères and Monts Jura (Crozet, Lélex and the Col de la Faucille, as one park) are in this guide and badged. Le Grand-Bornand and Thollon-les-Mémises are on the Magic Pass summer list but have only marked routes (see Set aside). The four French Portes du Soleil parks take neither pass. Single-operator tickets (PKL's shared ticket for Góra Żar, Palenica and Mosorny Groń in Poland, the Val di Sole Bike Pass, Livigno, the 3 Länder Bike Card) are mentioned in park notes, not badged. Loam Pass is North America only and doesn't appear.

## Badges

| Badge | Meaning | Parks |
|---|---|---|
| 🚫 Closed | Not operating, temporarily or for good | 3 |
| ⚡ New | Opened or added a major new section in 2025 or 2026 | 24 |
| 🏆 UCI World Cup | Has hosted UCI Downhill World Cup rounds | 20 |
| 🌍 UCI Worlds | Has hosted the UCI Mountain Bike World Championships | 10 |
| 🤝 Community/Non-Profit | Community-owned, publicly operated, or club-run | 5 |
| ⚠️ Surface Lift | Drag or surface lift, not a chairlift or gondola | 40 |
| easyLOOP | Drag lift fitted with the easyLOOP system, which tows the bike by its stem | 38 |
| ⏱ Limited Uplift | Specific days, times or ride counts only | 28 |
| 🎟 Gravity Card / Magic Pass / Portes du Soleil | See "Lift passes" | |

The list and its order live in `BADGE_ORDER`; labels and descriptions in `T.en.badges` / `T.en.badgeDesc`.

## Park list (park-list.csv)

`park-list.csv` is a spreadsheet copy of every park in the guide, one row per park: country, name, link slug, status (Open or Closed), place, card vertical and what it measures, the Steepness fan trail, lift station heights, lift, trail count and km, badges, confidence, last-checked date, the card's note and unconfirmed text, website and sources. It opens in Excel, Numbers or Google Sheets.

- **Keep it current.** Rebuild it with `node tools/park-list.js` after every change to park data, and commit it in the same change. `node tools/park-list.js --check` says whether it is out of date.
- **Closed parks stay in.** A park that stops running is never deleted. It keeps its card with the Closed badge, and its note says what closed it, when, and which source said so (dated where the source is), as with Špindlerův Mlýn, Polevsko and Wurbauerkogel. In the list it shows as Closed with that note. If it reopens, the badge comes off and the note says when. A park that is removed from the guide for another reason (no longer lift-served, never confirmed) moves to "Set aside" below with the reason, so it is still on record.

## Closed parks

<!-- CLOSED-PARKS:BEGIN -->
**Closed parks stay on record** (Jon's rule, December 2026). A park that closes keeps its card,
marked Closed, and gets a row here with the date, what closed and a source. Rows are never deleted:
a park that reopens or changes its name moves to the last table. `tools/check-closed-parks.py`
runs on GitHub after every change and fails if a park goes missing from these tables or from the
guide. The check reports the problem; it can't stop a change made directly on `main`, so fix a red
result when it appears.

#### Closed or paused, still on the guide

| Park | Location | Status | Since | What closed | Coming back? | Source |
|---|---|---|---|---|---|---|
| Bikepark Wurbauerkogel | Windischgarsten, Austria | Closed | By summer 2026; exact date not found | The lift, while a new four-seat chairlift is built; trails unmaintained | New lift listed to start 1 May 2027 | [Lift listing](https://www.360alpenland.com/oesterreich-poi/detail/430038502/4er-sesselbahn-wurbauerkogel.html), [Wurbauerkogel](https://www.wurbauerkogel.at/) |
| Špindl Bike Park (Svatý Petr) | Špindlerův Mlýn, Czechia | Closed | 2022; exact date not found | The bike park, during works to link the two ski areas; lifts still carry bikes | No date found | [Kudy z nudy](https://www.kudyznudy.cz/aktivity/trek-bike-park-ve-svatem-petru), [town site](https://www.mestospindleruvmlyn.cz/en/spindl-bike-park) |
| Bikepark Polevsko | Polevsko, Czechia | Closed | Before 2026; exact date not found | The bike park, still out of operation in May 2026 | No date found | [singltreky.cz, 6 May 2026](https://singltreky.cz/aktualne-z-trailovych-lokalit-6-5-2026/) |

#### Closed, no card on the guide

| Park | Location | Since | What closed | Source |
|---|---|---|---|---|
| Adventure Bikepark Bad Wildbad | Bad Wildbad, Germany | 31 December 2025 | The whole bike park, for good | [eMTB-News, 5 December 2025](https://www.emtb-news.de/news/?p=81815), [town site](https://www.bad-wildbad.de/en/bikepark) |
| Bikepark Burladingen | Burladingen, Germany | 2026; exact date not found | The bike park, until further notice; whether it had a lift was never confirmed | From "Set aside" below; source not recorded |
| La Pinilla | Riaza, Spain | March 2026 | The whole resort, bike park included; its operator is insolvent | [Nevasport, 11 September 2026](https://www.nevasport.com/noticias/art/71290/la-pinilla-no-podra-abrir-la-proxima-temporada-de-esqui-2026-2027/) |
| Formigal | Sallent de Gállego, Spain | Summer 2026 | The bike sector, for that summer | From "Set aside" below; source not recorded |
| Golte bike park | Mozirje, Slovenia | By June 2025; exact date not found | The bike park, reported closed by Trailforks users; the resort's site doesn't say | [Trailforks](https://trailforks.com/region/golte) |
| Narvikfjellet | Narvik, Norway | 25 April 2026 | The gondola, while a new one is built; due back January 2027 | [Narvikfjellet](https://www.narvikfjellet.no/en/openinghours) |

Bike Park Palenica (Ustroń), Sierra Nevada and Kanin may have stopped too, but no source settles it. They are under "Set aside" below.

#### Reopened, renamed or removed

| Park | What happened |
|---|---|
| Morillon family bike park (Grand Massif) | Renamed Morillon Enduro Bike Park (Grand Massif), December 2026 |
| Bernex Bike Park | Same park, now listed as Bike Park Bernex, December 2026 |
| Bike Park des Monts Jura – Domaine de la Faucille | Same park, now listed as Bike Park des Monts Jura, December 2026 |
| Brenta Bike Park (Pinzolo, Italy) | Marked closed for the summers of 2023 (that notice is no longer online) and 2025, then redesigned with easier trails as the [Doss Bike Area](https://www.ski.it/en/activities/doss-bike-area); its card keeps the old name until lift-served trails there are confirmed, December 2026 |
| Marbachegg flow trails | Same park, now listed as Marbachegg Flowtrail, December 2026 |
| Skimore Kongsberg (summer bike lift) | Removed 13 December 2026: no source says bikes ride the chairlift. Not a closure; see "Set aside" below |

<!-- CLOSED-PARKS:END -->

## What this tool does not do

- **Shuttle-only riding is excluded**, however good the descent, and so are pump tracks and trail centres without a bike lift. The test is "does a lift carry bikes to built or signed downhill trails", never "does the operator call it a bike park". Chairlifts, gondolas, cable cars and funiculars all count, as long as dedicated downhill trails start at the top. A drag lift counts and carries the Surface Lift badge, as in the Canada guide. Lifts that carry bikes only for touring (no built or signed descents) are left out.
- **Eighteen countries only.** Portugal, Greece and the rest of Europe are not covered yet.
- **Most UK bike parks are left out on purpose.** BikePark Wales, Antur Stiniog, Revolution, Dyfi, FlyUp 417, Forest of Dean, Hopton and Bringewood, Rostrevor, Ae, Innerleithen, Okeford Hill, Dirt Farm, Hafod, Descend Hamsterley, Gawton, Woody's, Cwmcarn, BMCC, One Giant Leap and Moelfre take riders up by van, truck or tractor. That is shuttle uplift, so only the four Scottish resorts with a lift for bikes (Nevis Range, Glencoe, Cairngorm and The Lecht 2090) are listed. The page says so under the map.
- **No road-trip planner.** The Canada guide's road-trip mode is not in this edition. The Europe road network it needs is built and reproducible (`tools/build_road_network_eu.py`), so it can be added later.
- **No prices.** Lift prices change every season; the Canada guide shows none either.
- **English only, for now.** The code is ready for more languages (see "Adding a language" below), but no other language has been added and the language menu stays hidden until one is.

## Possible set-asides

Still listed, but checked on 13 December 2026 (and again on 15 December) with too little to show that a lift carried bikes there in 2026. Each card says what couldn't be confirmed. Set each one aside if nothing new turns up for 2027:

- **Bike Park Stożek** (Poland): its own site would not load on 12, 13 or 15 December, even in a browser with access allowed, Trailforks was last updated in October 2025, and its last trail report is from October 2024.
- **Špindlerův Mlýn** (Czechia): the resort's current pages have no bike park section, only cycle routes and bikes carried on all lifts; the downhill park rests on an undated rules PDF. The town's bike park page shows only "Season 2022 – closed", and on 15 December 2026 the national tourism portal listed the park as closed since 2022 because of the ski link works, so its card now carries the Closed badge.
- **Soriška planina** (Slovenia): added on 13 December 2026 as a draft and now partly verified; the resort's English bike park page (2026 copyright) gives trails and ticket prices, but no season dates, and the summer timetable found dates from 2024 and 2025.
- **Bikepark Polevsko** (Czechia): added on 13 December 2026 as a draft; the national tourism portal describes the tow-served trails and their season, but the ski area's own site shows no bike information and no dated 2026 source was found. A map listing reportedly says the park will not run in 2026; that was not confirmed on a page that could be read on 15 December. On 24 December 2026 the ski area's own site said it has no plans to open the bike park this summer, and a singltreky.cz post of 6 May 2026 listed it as closed again, so its card now carries the Closed badge.

## Set aside

Checked and left out, with the reason:

- **Skimore Kongsberg** (Norway): Taken off on 13 December 2026. No page says bikes ride the chairlift: the old summer site (kongsberg-sommer.skimore.no) now forwards to the skimore.no home page, and Skimore's Kongsberg page names the Formula G track as the main summer attraction, with cycling and bike rental at the top but no bike lift, bike park or downhill trails. Add it back if Skimore publishes a summer bike lift.
- **Adventure Bikepark Bad Wildbad** (Germany): Closed permanently at the end of 2025 (town site: 'permanently closed'); uplift was mainly shuttle buses anyway.
- **Bikepark Burladingen** (Germany): Listed as closed until further notice in 2026 due to internal problems (possible new operator); lift status not verified, so not listed.
- **MTB Park Rureifel (formerly Hürtgenwald)** (Germany): Not lift-served (pedal-up trailpark; no shuttle).
- **Flowtrail Stromberg** (Germany): Not lift-served (trailpark).
- **Wald.Weit Trailpark Kiedrich** (Germany): Not lift-served (pedal-up flow trails).
- **Trailground Brilon** (Germany): Not lift-served (self-propelled singletrack loops).
- **Söllereck / Oberstdorf lifts** (Germany): No lift-served bike park found; Oberstdorf-Kleinwalsertal lifts only carry bikes for tours (and the Heuberg route is in Austria).
- **Flowtrail Kreuzberg (Bischofsheim, Rhön)** (Germany): Not lift-served: about 2 km flow trail (180 m drop) owned by the town and maintained by RWV Haselbach; riders pedal back up (2019 press article). No current bike lift found.
- **Enduro Trails Bielsko-Biała** (Poland): Out of scope as far as could be verified: well-known singletrack network with its own uphill trail; I could not find any source confirming that the Szyndzielnia gondola carries bikes. Trailforks lists gondola uplift for a wider Bielsko–Szczyrk region, which likely reflects the Szczyrk gondola.
- **Bike Park Palenica (Ustroń)** (Poland): Status unclear: Trailforks lists a 3-trail chairlift park but also marks the region closed/decommissioned and a trail permanently closed; no official page found.
- **Czantoria (Ustroń)** (Poland): Chairlift carries bikes, but no lift-served bike park or designated downhill trails are listed.
- **Wierchomla** (Poland): Summer chairlift carries bikes (bike fare listed) but no bike park or gravity trails are listed by the resort.
- **Świeradów-Zdrój (Ski & Sun gondola, Stóg Izerski)** (Poland): Gondola carries bikes, but the riding is the pedal-access Single Track pod Smrekiem network; no lift-served gravity trails found.
- **Karpacz (Kopa, Karpacz Ski Arena)** (Poland): Operator's summer lift page (Zbyszek chairlift) describes hiking only, no bike transport or trails.
- **Jaworzyna Krynicka / Zakopane (Kasprowy Wierch, Gubałówka)** (Poland): PKL lists these resorts without bike parks; its bike parks are only Góra Żar, Palenica and Mosorny Groń.
- **Wadowice Trails (Jaroszowicka Góra)** (Poland): New 2026 trail network, but pedal-up only (uphill trail), no lift.
- **Laworta (Ustrzyki Dolne)** (Poland): Lead, not confirmed: a PTTK page says the chairlift runs in summer because downhill routes for cyclists sit beside the ski run, and the forest district closed those downhill trails for tree work in early 2024. No current source says the lift carries bikes.
- **Dzikowiec (Boguszów-Gorce)** (Poland): Lead, not confirmed: Trailforks lists a red downhill trail (about 1 km, 187 m drop) below the ski lift, but no source says the lift carries bikes in summer.
- **Kaplicówka (Skoczów)** (Poland): Planned, not open: the town plans to rebuild the disused Pod Dębem chairlift as a bike lift with four downhill trails; in June 2025 the design was under way and trail funding was not secured.
- **Trasy Enduro Srebrna Góra** (Poland): Out of scope: riders go up by shuttle bus or pickup, not a lift.
- **Złoty Groń (Istebna)** (Poland): Out of scope as found: the year-round chairlift is not described as carrying bikes; the nearby Airduro trails have no stated lift access.
- **Muszyna bike park around the summer toboggan run** (Poland): Not confirmed: listed on Trailforks with a few downhill runs, but no page says how riders get up.
- **Szklarska Poręba, Rytro, Laskowa, Jurgów, Spytkowice, Myślenice, Góra Kamieńsk, Babia Góra Trails** (Poland): Searched on 13 December 2026; no lift-served bike park found. Rytro's trails are natural enduro trails with no lift, and Laskowa and Jurgów are listed as winter ski areas only.
- **Saint-Jean d'Aulps, Montriond, Abondance, La Chapelle d'Abondance (Portes du Soleil villages)** (France): Lifts give access to the Portes du Soleil cross-country/enduro network, but the Portes du Soleil lists only five bike parks (four in France: Les Gets, Morzine, Avoriaz, Châtel); no dedicated lift-served bike park found in these villages. Les Lindarets (Montriond) is part of the Avoriaz bike park.
- **Golm (Montafon)** (Austria): Official golm.at homepage shows no lift-served biking offer (only mountain carts); not confirmed as a bike park.
- **Ciocco Bike Circle (Barga, Tuscany)** (Italy): Uplift is a bookable bike shuttle, not a lift, so outside scope (venue of the 1991 MTB World Championships).
- **Golte bike park** (Slovenia): Small chairlift-served park at Hotel Golte; Trailforks lists it closed (reports June 2025, status May 2026) and the official golte.si cycling page gives no bike park details. Not confirmed operating in 2025/2026.
- **Bike Park Bovec** (Slovenia): Out of scope: new 2025 park, but uplift is by shuttle (no lift).
- **Bike park Ljubljana (KD Rajd)** (Slovenia): Out of scope: dirt/skills park, no lift.
- **MTB Trail Center Kočevje** (Slovenia): Out of scope: trail centre, no lift mentioned.
- **Rokytnice nad Jizerou (Horní Domky)** (Czechia): Out of scope as found: the lift carries bikes for touring descents but no bike park is described.
- **Harrachov (Čertova hora)** (Czechia): Out of scope as found: chairlifts carry bikes to the summit for touring; VisitCzechia's Harrachov summer page describes no bike park/downhill trails.
- **Benecko** (Czechia): Not yet: a new skills centre and trails are planned (2026 news), but no lift for bikes is stated.
- **Ramzová, Malá Úpa, Hlinsko, Herlíkovice, Zadov, Deštné v Orlických horách, Pec pod Sněžkou / Černá hora, Javorový vrch** (Czechia): Searched on 13 December 2026; no lift-served bike park found. Herlíkovice, Zadov and Deštné offer bike rentals only, and Černá hora offers e-bikes and scooters.
- **Bachledka (Bachledova dolina)** (Slovakia): Out of scope as found: the 10-seat cable car carries bikes only for marked cross-country touring loops; no downhill bike park on the official cycling page.
- **easyLOOP pins checked on 17 December 2026** (from the easyLOOP system's own bike park map, about 70 pins). Added: Bikepark Simonhöhe (the resort's page lists easyLOOP bars), Bollekollen and SkiBikeHike Ulricehamn (pin only), then Combe Saint-Pierre, BikePark Valbirse, Marbachegg, Mühlwald Trails (Zöblen), Heipark Tošovice and Bike Park Bernex. Only Simonhöhe, Combe Saint-Pierre (one listing plus the pin) and the existing Green Hill, Heumödernlift, Miro, Pohorje, Kranjska Gora and similar entries name easyLOOP in their own text; the other badges rest on the pin. Fieberbrunn is covered under Saalbach Hinterglemm (shared lift network). Not added, because no lift-served downhill park could be confirmed: **Bad Marienberg-Unnau / Schorrberg** (Germany; the club lists its bike park as temporarily closed, and the easyLOOP mention is from a rider guide only), **Bikepark Wissen** (Germany; jump and dirt lines, lift use unclear), **Poseka, Ravne** (Slovenia; pedal-up), **Arvika / Rackstadbacken** and **Valfjället** (Sweden; no summer bike lift found), **Heidendorf / GIW** (Switzerland; no bike park found), **Laguiole** (France; summer downhill biking is listed but no lift-served bike park or lift details), **Chalmazel** (France; chairlift used by an enduro circuit and a bike park with jumps, but no lift-served downhill trails confirmed). Leogang, Petzen, Châtel and Avoriaz are already listed; no easyLOOP mention was found on their pages, so they carry no easyLOOP badge. The pins left unchecked here were checked on 21 December 2026 (next item). **New Zealand:** a search found no easyLOOP installation there; the Ride MTB article only says word of the system reached New Zealand.
- **easyLOOP pins checked on 21 December 2026** (the rest of the same map; its pin list, 71 pins, was read in full this time, and it held four pins the 17 December pass had not listed: OD Trails, Saariselkä, Weitnau and Frammersbach). Added: **OD Trails** (Oberndorf in Tirol; the tourism board names the easyLOOP T-bar), **Sappee Bike Park** (Finland; its own trail page lists a T-bar/easyLOOP lift), **Amiata Freeride Bike Resort** (Italy; chairlifts plus a ski tow opened to bikes in June 2026), **The Lecht 2090** (Scotland; an easyLOOP uplift replaced the chairlift for bikes in summer 2026, which reverses the June 2026 set-aside above) and **Bike Park Opálená** (Czechia; opened in summer 2026 with a tow, added as a draft because its own site refused automated access). Not added: **Season Hill, Izvoare Resort, Veverița Sky Slope and Cheile Grădiștei** (Romania; outside the guide's countries at the time, and no page read then said a lift carries bikes there. Romania was added later the same day, and Veverița turned out to be Vatra Dornei Bike Park, now in the guide; see the Romania entry below: Cheile Grădiștei has XCO and downhill trails and hosted the 2024 European MTB Championships, but no uplift is described); **Nesfjellet** (Norway; no bike lift was found on 21 December, but its own bike park page names the easyLOOP T-bar, so it was added on 22 December, see the next entry); **Høgevarde** (Norway; set aside here, then added on 22 December, see the next entry); **Skeikampen** (Norway; added on 22 December, see that entry) and **Vassfjellet** (Norway; see the 22 December entry); **Kisa MTB Park** (Sweden; still no official website or recent source); **Vedbobacken** (Västerås, Sweden; no summer bike lift found) and **Bruket** (Järfälla, Sweden; the pin is the local cycling club's, and the tourism listing describes a jump park and a trail with no lift); **Mössebergsbacken** (Falköping, Sweden; the pin's address is in Falköping. A tourism PDF lists four downhill trails with rules for lift-assisted cycling, but it is undated and the ski hill's own page describes winter only: a lead to check next summer); **Saariselkä** (Finland; only a tour seller's page mentions a bike park, with no lift details); **Ski centrum Drozdovo** (Slovakia; added on 22 December, see that entry); **Dikram s.r.o.** (Czechia; the operator pin sits near Svoboda nad Úpou in the Krkonoše, and no bike park could be tied to it); **Bikepark Klausenmühle / Bergsportverein Weitnau** (Germany; listed as a small dirt-jump park, no lift found) and **Bikepark Frammersbach** (Germany; Trailforks lists it as a skills park, not lift-served).
- **Kläppen** (Sweden): Out of scope as found: the gondola carries bikes, but only up to Trollsterleden, a 2 km family gravel loop at the top; no lift-served downhill trails confirmed.
- **Orsa Grönklitt** (Sweden): Not confirmed: the official page describes only a three-week test of lift-assisted biking (Tuesdays and Thursdays, weeks 29–31) with no year, and a downhill trail still being built.
- **Gesunda (Gesundaberget)** (Sweden): Not confirmed: no current official source shows the lifts running for bikes; the newest listing found dates from 2020.
- **Kisa MTB Park (former Tolvmannabacken)** (Sweden): Not confirmed: no official website found, and the newest rider report is from 2022.
- **Kesberget, Hemavan, Romme, Björnrike, Vemdalen, Klövsjö, Bjursås, Sunne** (Sweden): Searched on 13 December 2026; no lift-served bike park found. SkiStar's Trail Parks have no bike lift.
- **Mössebergsbacken** (Falköping, Sweden): re-checked on 23 December 2026. Trailforks says a lift has run for bikes on summer Saturdays since June 2020, but the municipality's pages describe winter only and nothing shows an easyLOOP lift; still a lead to check in summer 2027.
- **Nordic rewrite, 23 December 2026: claims left off the cards.** The easyLOOP badges on Åre, Laajis and Ruka come from an earlier check and none of the parks' own pages mentions easyLOOP (worth confirming against the system's map). Åre's Bergbanan funicular runs in summer, but no source says it carries bikes. Åre's downhill World Cup is dated 1995 by Åre's tourism site and 1996 by MBR. No full EWS round was found at Åre and no Swedish championship at Järvsö. Idre as "Sweden's southernmost high fell" was unsourced and was dropped. The NM 2020 trail at Drammen is probably named after the 2020 national championships held there, but no source says so. Martin Söderström (SRAM gives Falun as his home) and Hampus Rocksjö (home trails about 30 minutes from Isaberg) are not tied to any park. Gravity Logic's own client list credits it with SkiBikeHike Ulricehamn's master plan only. Vallåsen's end of skiing in 2021 rests on one source. Pole has no confirmed link to Kuopio, so there is no Pole angle for Tahko. Tornari Bikepark (Klaukkala, near Helsinki) was seen as Finland's Bike Park of the Year 2026 in a headline only; it is not in this guide and was not checked for a bike lift.
- **La Pinilla** (Spain): The resort closed in 2026 and its bike circuit is closed until further notice.
- **Sierra Nevada** (Spain): Ran a bike park in earlier summers; the 2026 official summer information does not mention bikes on the lifts.
- **Formigal** (Spain): The bike sector does not open in summer 2026.
- **Astún** (Spain): A rider report says the lifts do not carry bikes; no official source found either way.
- **Irrisarri Land and Avià** (Spain): Out of scope: uplift is by truck or shuttle, not a lift.
- **Narvikfjellet** (Norway): The gondola carries bikes, but it stays closed through 2026 while a new gondola is built; the new one opens in January 2027. Check for summer 2027.
- **Voss Gondol (Hangurstoppen)** (Norway): The gondola carries bikes, but the trails at the top are a skills trail and a short downhill trail served by a ski conveyor, opened in June 2026; no lift-served downhill park is described.
- **Skeikampen** (Norway): in the guide since 22 December 2026, when the operator's own bike park site (ski-and-bike.com) was found; the resort's own pages still describe only a family trail, pump track and skills zone.
- **Myrkdalen** (Norway): The summer chairlift does not take bikes; the bike offer is a pump track and family trails.
- **Oppdal** (Norway): Oppdal Sykkelarena is a free pedal-up flow trail area in town; no lift-served bike trails found.
- **Harstad Bike Park** (Norway): Out of scope as found: a Velosolutions park on a 50 m hill with World Cup pump tracks, descents and an e-bike climbing trail; no lift, tow or conveyor for riders found (checked 14 December 2026 after a local rider's tip).
- **Tveit skisenter (Kristiansand)** (Norway): Lead, not confirmed: Visit Norway says the ski lifts carry riders to a downhill track in summer, but the listing is undated and points to Facebook for current information.
- **Kvitfjell** (Norway): The summer pages offer bike rental and guided tours only; no bike lift.
- **Sirdal Fjellpark** (Norway): No summer bike lift or downhill trails on the official pages.
- **Beitostølen Trail Arena** (Norway): Family green and blue trails reached from the lift's top station; no source says the lift carries bikes.
- **Stranda (Strandafjellet)** (Norway): The summer gondola pages say nothing about bikes or bike trails.
- **Skimore Oslo (Tryvann) and Kirkerudbakken** (Norway): Their summer pages describe a climbing park and ski slopes only; no lift-served bike park found.
- **Glenshee** (United Kingdom): The chairlift carries bikes, but the resort says its trails are not built or maintained, so it fails the "built or signed downhill trails" test.
- **Zugliget chairlift (Libegő), Budapest** (Hungary): Does not carry adult bikes.
- **Naturland** (Andorra): the "Shuttle" between the 1600 and 2000 areas is not shown to carry bikes, and the bike offer is trails and an e-bike network.
- **Ordino Arcalís** (Andorra): the Tristaina gondola does not take bikes.
- **Grandvalira** (Andorra): the Portelles chairlift and the Canillo and Soldeu gondolas serve e-bike trails only; no lift-served downhill park.
- **Dunoon gondola** (United Kingdom): still a project in planning (March 2025).
- **Chepelare / Mechi Chal** (Bulgaria): has a 3.5 km downhill track with a 713 m drop (June 2026), but no source says a lift carries bikes.
- **Valdezcaray** (Spain): the bike park is only a project under environmental review.
- **Masella, Port del Comte, Alto Campoo, Javalambre, Valdelinares and Candanchú** (Spain): no lift-served bike park found on their pages or in 2026 roundups.
- **Bikepark Koliba** (Slovakia): four trails above Bratislava, but no lift confirmed.
- **Tatranská Lomnica, Chopok juh, Skalka, Košice (Jahodná) and Zuberec** (Slovakia): no lift-served bike park found; Skalka offers ski-touring routes only.
- **Nuuksio Bikepark (Swinghill)** (Finland): offers "lift cycling" on 13 trails, but only a 2025 season was found, the lift type is unknown and the hill is about 65 m.
- **Ellivuori** (Finland): eight trails, but no lift mentioned.
- **Himos, Vuokatti, Messilä, Talma and Serena** (Finland): no bike park pages found.
- **Cerkno** (Slovenia): the bike park sits beside the Počivalo chairlift, but no source says bikes ride it, and no summer dates were found.
- **Vogel** (Slovenia): one 1.5 km sand track off the Orlove Glave chairlift, with bikes on the lift not stated; the main cable car is closed until 1 December 2026.
- **Jamnica / Peca** (Slovenia): no lift.
- **Kanin** (Slovenia): bikes rode the cable car in 2017; no recent source.
- **Norefjell, Gaustablikk and Grefsenkollen** (Norway): no bike lift found.
- **Vassfjellet** (Norway): a lead, not in the guide. The operator's own page (summer 2025, edited 26 March 2026) says bike trails in all colour grades opened on 9 August 2025 beside the Poma lift and ski belt in the children's hill, that it is not yet a full bike park, that bikes could not ride the chairlift until bike mounts were fitted, and that building the planned bike park was hoped for from spring 2026. A bike directory (Norway by Bike) says the operator's 2026 ticket information confirms bikes on the chairlift and riding in Leklia, but no 2026 operator page could be read to check it (the 2025 ticket page says bikes cannot go on the chairlift, and Leklia is the children's ski area on the operator's winter page). It goes in if the operator confirms a summer 2026 bike lift.

Checked on 16 December 2026 against Magic Pass's summer list filtered to "Mountain Bike" (the Magic Pass destinations that are not in the guide), and left out:

- **Les Diablerets** (Switzerland): The Isenau gondola has been closed since 2017; the Isenau Bike route is pedal-up.
- **Melchsee-Frutt** (Switzerland): The gondola carries bikes, but only a natural descent to Stöckalp was found, with no built trails.
- **Anzère** (Switzerland): Lift-accessed marked loops (Arnica, Gentiane, Tulipe) and no bike park found.
- **Charmey** (Switzerland): The Vounetz gondola exists, but mountain-bike routes there are a project that has not been built.
- **Ovronnaz** (Switzerland): The Jorasse chairlift serves marked tour routes only; the descent track found is a scooter route.
- **Gstaad (Wispile and Eggli)** (Switzerland): Lifts carry bikes for tours; no bike park or flow trail found.
- **Rosswald** (Switzerland): The only descent found is a 9 km easy route on roads and tracks.
- **Unterbäch (Brandalp)** (Switzerland): Chairlift for tours and the Augstbord Enduro route; no bike park.
- **Saas-Almagell (Furggstalden – Heidbodmen)** (Switzerland): The lift's own note says no downhill bikes are carried.
- **Grimentz-Zinal** (Switzerland): Only a skills park and cart and scooter runs found at Sorebois and Bendolla; no flow trail or bike park.
- **Le Grand-Bornand** (France): Marked cross-country routes on the Rosay gondola and Lachat chairlift; no bike park found.
- **Thollon-les-Mémises** (France): The gondola serves two marked routes (blue and red), no downhill park.

Also checked and left out in Switzerland because the lifts carry bikes only for tours or family areas: Savognin (Funsportstrecke Somtgant), Scuol (Motta Naluns), Lenk (Betelberg), Adelboden, Gstaad (Eggli), Pizol, Klewenalp, Hoch-Ybrig, Monte Tamaro, Andermatt, Gryon bike park, Grimentz (Bendolla), Atzmännig, Vallée de Joux / Dent de Vaulion, Bikepark Thunersee shuttle trails (Rabenfluh, Goldiwheel, Blueme), Bikepark Zürich.

- **easyLOOP pins re-checked on 22 December 2026** (the five Romanian pins, Drozdovo and the four Norwegian pins that were still open; each official site was read where it would load). Added: **Nesfjellet Bike Park** (Nesbyen, Norway). Its own bike park page says the T-bar "is equipped with the EasyLoop system" and describes lift-based riding; the park opened in summer 2025, and its 2026 page says every trail is open and a red technical trail has been added. This reverses the 21 December set-aside. **Høgevarde Trail Centre** (Flå, Norway) was added later the same day. A first read had set it aside: the resort and Visit Norway call the Vardefjellvegen road the easiest way to the start of the red trail Battle Scar, and the summer ticket shop had already switched to winter pages. Then a summary of the 2026 summer hours page, which names a bike lift and a shuttle bus, was supplied, and Hallingdal Rides (rides.no) says the Fjellheisen "med EasyLoop-system" runs 10:00-16:00, by booking on Saturdays and Sundays, with a shuttle linking the office, Heimseter, Forkbeard and the Fjellpark. The resort's home page says "lift-based cycling" and its August 2025 trail map draws a lift line with a bike symbol beside Battle Scar. The card is marked partly verified: no hogevarde.no page names easyLOOP, the hours page itself could not be read, and the two copies of the hours disagree on when the shuttle season ends. **Skeikampen Bike Park** (Norway) and **Bike Park Drozdovo** (Slovakia) were added after sources were supplied. Skeikampen's own bike park site (ski-and-bike.com) says "We use the Easy Loop System on Aidonheisen", that the blue flow trail Valkyries Flight was finished in summer 2026, and gives the 2026 lift days; the resort's own pages had only a family trail and pump track, which is why it was set aside earlier. Drozdovo's own pages list ten one-way downhill trails, weekend hours, a €15 day ticket and a "lower lift station"; the lift's type comes from BikeParksMap, so that card is marked partly verified. Not added: **Vassfjellet** (Norway), see its entry below. **Romania:** nothing found that changes the 21 December result. Veverița is in the guide as Vatra Dornei Bike Park; Cheile Grădiștei, Season Hill and Izvoare stay set aside, as listed below.

- **Romania, checked 21 December 2026** (one pass across the country, with Jon's own list of six parks as leads; all six are in). Added: **Bike Park Postăvarul**, **Bike Resort Sinaia** (draft), **Bikepark Azuga**, **Bike Park Mărișel**, **Șuior Bike Park**, **Straja Extreme Park** (draft), **Vatra Dornei Bike Park (Veverița)** and **Brava Bike Park** (draft). Not added:
  - **Păltiniș Arena (Arena Platoș)**, Sibiu: Trailforks lists a chairlift and a day ticket, but its trail reports date from 2021 to 2023, the resort's site has winter pages only, and the January 2026 4X race rules ban bikes from the lifts outside the race.
  - **Cheile Grădiștei**, Fundata: hosted the 2024 European MTB Championships and has flow and downhill lines, but no page says bikes ride its chairlift or tows, and the 2026 Youth European Championships guide mentions only a shuttle.
  - **Season Hill**, Poiana Brașov: its logo is among easyLOOP's projects, but its summer page offers only bike rental, with no trails.
  - **Izvoare**, Maramureș: an easyLOOP map pin; the resort has T-bars and a new chairlift, but no bike trail or bike lift was found.
  - **Cozla**, Piatra Neamț: a downhill track beside the town's gondola, but only an aggregator page says the gondola carries bikes; the gondola's own site says nothing about bikes.
  - **Bistrița (Wonderland, Dealul Cocoș)**: a chairlift with bike racks and two trails in 2021 and 2022; nothing found since.
  - **Vărșag (SkiVarsag)**, Harghita: a 2021 article says bikes ride the chairlift to a 1.2 km track; no later source, and the resort's site is gone.
  - **Harghita-Mădăraș**: only an undated bike camp listing mentions a "bike lift"; the lift operator's lease ends on 22 December 2026.
  - **Predeal (Clăbucet)**: only an aggregator page says the chairlift has bike racks; no bike park or downhill trails found.
  - **Parâng**, Petroșani: a 4.3 km bike trail is still planned (December 2026); no bike lift.
  - No lift-served bike riding found at Ciocanu (Bughea de Jos), Bușteni, Rucăr, Râșnov, Cristian, Rânca, Șureanu, Semenic, Muntele Mic, Arieșeni, Vârtop, Băișoara, Feleacu, Stâna de Vale, Cavnic, Borșa, Durău, Rarău, Harghita-Băi, Bucin, Bálványos, Sovata, Toplița or Colibița.

## Not yet checked

Candidates the research named but didn't reach. Some will turn out to be lift-served parks.

- **Switzerland:** Stoos, Sörenberg, Airolo, Bikepark Linthal / Braunwald, Moléson, Les Marécottes, Meiringen-Hasliberg, Grindelwald First, Mürren Allmendhubel, Sattel-Hochstuckli, Toggenburg / Wildhaus, Mayens de Conthey, La Berra, Les Paccots, Schwarzsee, Veysonnaz / Thyon, Champex, Brigels, Robella Val-de-Travers, Sainte-Croix / Les Rasses, Nax
- **Germany:** Warsteiner Bikepark, Bike park on the Schorrberg, Bad Marienberg, Bikepark Boppard, Bikepark Diez, Bikepark Fichtelberg-Sehmatal / Oberwiesenthal, Klingenthal, Bikepark Rabenberg, Spitzingsee, Nebelhorn / Ofterschwang, Pfronten / Breitenberg, Hohenbogen, Sankt Englmar
- **France:** Peyragudes, Luchon-Superbagnères, Guzet, Le Mourtis, Monts d'Olmes, Gourette, La Pierre Saint-Martin, Grand Tourmalet, Le Lioran, Le Mont-Dore, Villard-de-Lans / Corrençon, Lans-en-Vercors, Le Collet d'Allevard, Saint-Pierre-de-Chartreuse, Les Contamines-Montjoie, Les Houches, Megève / Combloux, Flaine, Samoëns, Praz-de-Lys Sommand, Valmorel, Saint-François-Longchamp, Sainte-Foy-Tarentaise, Valmeinier, La Norma, Aussois, Superdévoluy, Réallon, Montclar / Le Sauze / Val d'Allos, Les Rousses, Gérardmer, Ballon d'Alsace / Le Markstein / Schnepfenried, Mont Aigoual
- **Austria:** Nordkette Singletrail, Bikepark Tirol Steinach, Hochkössen, Zillertal, Bikepark Mönichkirchen, Stuhleck, Kreischberg, Gerlitzen, Bikepark Hopfgarten, St. Johann in Tirol, Wagrain, Flachau, Lofer, Zell am See Schmittenhöhe, Hinterstoder, Schlick 2000, Fieberbrunn, Reiteralm Junior Trails, Funbase Holzmeisterlift
- **Italy:** Aprica, Folgarida-Marilleva and Pejo, Dolomiti Bike Galaxy areas not individually checked, Doganaccia, SWUP Bike Park Campo Felice, Bielmonte, Limone Piemonte, Sestriere/Sansicario/Cesana, Monte Bondone, Piancavallo, Zoncolan/Ravascletto, Sella Nevea, Forni di Sopra, Sappada, Madonna di Campiglio

The countries with fewer than 10 parks (Andorra, Hungary, the United Kingdom, Bulgaria, Slovenia, Spain, Norway, Slovakia and Finland) were searched again on 13 December 2026; what was found is added above or listed under Set aside. Hungary's Eplény is still described as the country's only legal gravity bike park (August 2026).

The countries with 10 to 20 parks (Czechia, Sweden and Poland) were searched again the same day. Czechia gained TrailPark Plešivec, Bílá, Říčky and Polevsko, and Sweden gained the Funäsdalsberget gondola. No new Polish park could be confirmed; the leads are under Set aside.

Outside the guide's 17 countries, lift-served parks were found at Kopaonik (Serbia, six-seat chairlift with bike racks, three trails), Jahorina (Bosnia and Herzegovina, Poljice gondola, one 3 km trail) and Postăvarul in Poiana Brașov (Romania, chairlift access from 2025). Adding a country needs its coat of arms, colours and map bounds, so these wait for a decision. Romania was added on 21 December 2026 at Jon's request; Serbia and Bosnia and Herzegovina still wait.

## How park cards are written

The standard for all four PMR park guides (USA, Canada, New Zealand and Europe), set by the
author in December 2026. It starts with the German parks in the Europe guide; the other cards
follow later.

**Voice.** The author's own, "redfoxrun" (their Pinkbike handle): plain, short, data-first
sentences that say what is not known. Never invent ride experiences, and never write as if the
author rode somewhere unless they say so.

**What makes a park different.** Cover what applies and skip what doesn't:

- the nearest big city, and how far it is in a straight line
- **Funiculars and easyLOOP systems: call them out in almost every case.** Funiculars above all,
  because they are relatively unique. An easyLOOP is a tow hook that lets a drag lift pull bikes
  by the stem. Mention any other lift only when it's worth knowing about
- a well-known racer from the town or the area
- bike and component makers nearby (in Germany, for example, YT, Tune, Intend, Rohloff,
  Trickstuff, Sixpack Racing, Newmen, 77designz and Reverse Components)
- races, festivals and local history or geography (for example, whether a French park is in
  Alsace or Lorraine)

For more European makers, start with [Pinkbike's round-up of little-known continental
manufacturers](https://www.pinkbike.com/news/round-up-16-little-known-continental-european-manufacturers-making-exciting-stuff.html).

**Sources.** Every claim needs one that can be checked. If there is none, leave the claim out.

## Working with Claude on this file

- All data sits in one block at the top of the script: `THEMES`, `BADGE_ORDER`, `T` (all interface text), `PARKS`, `PROVINCES`. Logic follows.
- **Adding a park** is one entry in `PARKS`. Give it `conf`, `checked`, `sources` and, where something isn't confirmed, `unconfirmed`. Counts, the hero pills, the story text, the zoom buttons, the map and both charts update themselves. `vertM: null` is fine: the card shows "—".
- **Countries** are in `PROVINCES`. The name is kept from the Canada guide on purpose (also `park.province`, `provColor`…) so fixes port between the files without a rename. Read "province" as "country". A new country needs a colour that holds 3:1 against every theme surface: check with `python3 -I tools/check_colors.py index.html`.
- **Map outlines** (`EU_LAND_GEO`) are Natural Earth 1:50m countries and lakes, cut to `LAND_BOUNDS` (lon -30..62, lat 26..75). The map can't pan or zoom out past that box, so its cut edge never shows; the box in `tools/build_land.py` must match; **place labels** (`EU_CITIES`) are Natural Earth 1:10m populated places. Rebuild with `tools/build_land.py` and `tools/build_cities.py`; download commands and arguments are in `tools/MAP-DATA.md`.
- **Terrain shading** (`EU_RELIEF`) is a 1500 px grey WebP embedded as base64 (about 200 KB of the file), placed over `RELIEF_BOUNDS` and blended with CSS `mix-blend-mode: hard-light`. Rebuild: `python3 -I tools/build_relief.py --list 6` lists the 80 Terrarium tiles to fetch from `https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png` into a folder named as `z-x-y.png`, then `Z_EXAG=6 python3 -I tools/build_relief.py <folder> relief.webp 6 1500 50`, and paste the base64 of `relief.webp` into `EU_RELIEF`. Strength is set by zoom in the script: `RELIEF_MAX_OPACITY` for the whole of Europe, fading to `RELIEF_MIN_OPACITY` between zoom `RELIEF_FADE_FROM` and `RELIEF_FADE_TO`, so the ridges don't bury the pins at country zoom. `RELIEF_BOUNDS` stops at longitude 6° W, so Manzaneda in Galicia (7.3° W) sits just outside the shading; widen the bounds and rebuild if that matters.
- **The peak chart** (`renderPeakChart`) is byte-identical in all four PMR park guides. Change it in all four or none.
- **Mountain tab styles** (every style but Classic, and the icon grid) are one block marked `MOUNTAIN TAB STYLES (shared)`, the same in all four guides. What is Europe's own sits in the `MV` settings object just above it: the map frames (Alps and all of Europe, in degrees), the land shapes, country colours, the "~" before estimated verticals and how a park card opens. Change the shared block in all four guides or none, then run `tools/check-shared.py` (see Sister guides). `CLAUDE.md` has the same rules for Claude.
- **Clustering:** nearby parks share a numbered bubble until zoom 9, because Alpine parks sit a few pixels apart at the whole-Europe view. Tap a bubble or a country button to separate them. A map popup links to the park's card.
- **Languages:** see "Adding a language" below. Text the reader sees goes in `T` or in a `{en: …}` field, never straight into the HTML or the logic, and numbers and dates go through `fmtNum()` and `formatChecked()`.
- Park text is injected without escaping. That's fine while this file is the only source; escape it if data ever comes from a form or feed.

## Adding a language

The page is English only, but everything that changes between languages now goes through one place, so a new language is data work, not a code change:

1. Add it to `LANGS` (code, the name shown in the menu, and a locale such as `fr-FR` for number and date formats). The language menu appears as soon as `LANGS` has two entries; with English alone it stays hidden.
2. Add a `T.xx` block. Any key it lacks is copied from English at start-up, so a half-done translation shows English in the gaps rather than breaking. Counts use `{one, other}` forms (see `searchCount`), picked by the browser's plural rules for that language.
3. Add `xx` beside `en` in the text fields of `PARKS`, `PROVINCES` and `THEMES`, and a `NUM_WORDS.xx` list.
4. Run `node tools/check-langs.js xx` to list what is still missing (it works before step 1 too, to size the job). Exit code 0 means complete.

What already follows the language: every label and message, the page title, button names for screen readers, the "Other bike parks" row text, the licence line, the map's terrain credit and offline message, numbers (1,508 m in English, 1 508 m in French), the last-checked dates, units and the colon after a label (French puts a space before it). Search matches English and the chosen language. The choice is kept in the browser and in the link (`?lang=xx`, or `#lang=xx` through the PMR page), and the share buttons add it.

Two things inside the shared Mountain tab block still print numbers in English style (the spike map scale and the peak chart's level labels, both `toLocaleString('en')`). Change them in all four guides at once when a guide gets a second language. The Canada guide shows French a different way (one toggle button, French text in the data); the two can be brought together then.

## Sister guides

This guide is one of four PMR lift-served bike park guides. Each one is its own repo
with its own single `index.html`, and each links to the other three from the
"Other bike parks:" flag row under its title.

| Guide | Repo | Live page |
|---|---|---|
| USA | `postmillennium-MTB/USA-bike-parks` | postmillenniumrenaissance.com/parks-us/ |
| Canada | `postmillennium-MTB/Canada-mtb-parks` | postmillenniumrenaissance.com/parks-ca/ |
| New Zealand | `postmillennium-MTB/kiwi` | postmillenniumrenaissance.com/kiwi/ |
| Europe | `postmillennium-MTB/euro` | postmillenniumrenaissance.com/euro/ |

Nothing is shared at runtime. These blocks are copied into every guide and must stay
identical:

- **Mountain tab styles:** everything between `MOUNTAIN TAB STYLES (shared)` and
  `END MOUNTAIN TAB STYLES` (the icon grid and every chart but Classic), and its styles
  between `MOUNTAIN STYLE GRID CSS (shared)` and `END MOUNTAIN STYLE GRID CSS`. Each guide
  sets its own frames, colours, groups and data hooks in the `var MV = {...}` object just
  above the script block, never inside it.
- **Classic peak chart:** `function renderPeakChart`. Each guide only supplies the items.
- **"Other bike parks:" flag row:** the styles between `SISTER GUIDES ROW STYLES (shared)`
  and `END SISTER GUIDES ROW STYLES`, and the markup between `SISTER GUIDES ROW (shared)`
  and `END SISTER GUIDES ROW`. Each guide sets the five `--sg-*` colours and hides its own
  flag outside the block. The flags are drawn inline, so they need no image files.
- **`tools/check-shared.py`**, the script that compares all of the above.

The rule: change a shared block in all four guides or in none. After a change, run
`python3 -I tools/check-shared.py` from any one repo with the other three cloned next to
it, or add `--github` to compare what is on GitHub. It prints OK for each block or shows
the lines that drifted. A new feature that every guide should get belongs in a shared
block, with the per-guide settings kept outside it.

**Same inclusion rule in all four, and the same "What counts?" list:**

- Chairlifts: yes
- Gondolas: yes
- Surface lifts (drag lifts such as T-bars and platters, marked with the Surface Lift badge): yes
- Funiculars: yes
- easyLOOPsystem (a tow hook that lets a drag lift pull bikes by the stem): yes, with its own badge in Europe and Canada
- Shuttles: no

A park is in when one of the "yes" lifts carries bikes up to dedicated downhill trails. Pump
tracks and skills parks are out, whatever the operator calls them, and so is shuttle-only
riding (a park that is mostly lift-served and shuttles one lower section stays in). Each guide
states the rule on the page (USA and Canada in the footer, in French too in Canada; New Zealand
and Europe in the note above the map), so a change to the rule goes into all four.

The USA and Canada guides also share the cross-border road-trip data. Their `tools/`
folders are identical: `install-road-network.py` writes the same `NA_ROADS` road network
into both pages, and `sync-other-parks.js` copies each country's parks into the other
guide's road trips.

**Possible later move:** keep one master copy of each shared block and have a small
script copy it into the four pages before upload. That ends the hand copying, but it adds
a build step to a workflow that today is "replace `index.html` in GitHub's web UI". Not
done yet; until then the drift check is the safeguard.

## Ideas for later: two Mountain view mockups

On 23 December 2026 five more styles (Ridgeline, Country columns, Country mosaic, Steepness fan, Altitude columns) were mocked up and then built into the guide; see What this tool does. The Descent stack was built on 23 December 2026 as a Europe-only extra under the Classic skyline (see What this tool does). On 12 December 2026 four ideas for the Mountain view were mocked up. The Spike map and Summit crown were built; these two were not, and are kept here so they can be picked up later. Both pictures use the guide's data as it stood that day (207 parks, 81 with a published vertical drop, before Sweden was added). The working mockup pages are in `docs/mockups/` and open in any browser.

**Ridgeline** ([`docs/mockups/ridgeline.html`](docs/mockups/ridgeline.html)): one ridge per country, stacked from north at the back to south at the front. Each peak is a park, placed west to east by longitude, with its height set by its vertical drop on one shared scale. Tapping a peak shows the park; tapping a country chip lights up its ridge.

![Ridgeline mockup: one wavy ridge per country, with tall peaks in France, Italy and Switzerland](docs/mockups/ridgeline.png)

- Strong at a glance on a wide screen: the Alps stand out at once.
- Needs sideways scrolling on a phone, and country labels hide behind ridges where they cross (Austria and Slovenia in the picture).
- Only parks with a published vertical drop appear.

**Descent stack** ([`docs/mockups/descent-stack.html`](docs/mockups/descent-stack.html)): the parks you pick stack into one tower of vertical drop, measured against the Eiffel Tower, Burj Khalifa, Ben Nevis, Mont Blanc and Everest. It has presets (Alpine giants, tallest in each country, random five), a laps counter from 1 to 10, and a running total.

![Descent stack mockup: five Alpine parks stacked to 10,510 m, past Mont Blanc and Everest](docs/mockups/descent-stack.png)

- The most playful of the four, and easy to share ("five Alpine parks out-descend Everest").
- Works as an extra next to Classic rather than a replacement for a map view.

Both have since been built: the Ridgeline is in all four guides' shared block, the Descent stack in Europe's.

## To do

- **Place labels for the newer countries.** `GUIDE3` in `tools/build_cities.py` still lists only the first twelve countries, so Sweden, Spain, the United Kingdom, Bulgaria and Hungary get the sparser labels of a neighbouring country. Add `SWE`, `ESP`, `GBR`, `BGR` and `HUN` and rebuild `EU_CITIES` if more town names are wanted there.
- **Second research pass** for Austria and Italy, starting with the "Not yet checked" list, and lift-base coordinates for the pins of the thirteen countries researched later.

## Credits

Built with Leaflet.js (BSD 2-Clause) and Leaflet.MarkerCluster (MIT). Map outlines and place names from Natural Earth (public domain). Terrain shading from Terrain Tiles on AWS Open Data (Mapzen/Tilezen), built from SRTM, GMTED2010, ETOPO1, EU-DEM (produced using Copernicus data and information funded by the European Union) and national elevation data including Kartverket (Norway, CC BY 4.0). Background patterns adapted from US Design Patents No. 12,657 and No. 268,339, both expired. Fonts from Google Fonts (the one outside request).

## Icons

When the guide needs a new icon, look in these sets first, in this order, so new icons match the line style of the ones already here (24 px grid, 2 px stroke, round ends, `currentColor`):

- **Lucide** (lucide.dev, ISC License): the first choice; most of this guide's icons come from it.
- **Tabler Icons** (tabler.io/icons, MIT License): when Lucide has nothing suitable. Tabler's `building-eiffel-tower` was tried as the Europe guide's mark in December 2026 and replaced.
- **Google Material Symbols** (fonts.google.com/icons, Apache License 2.0): when neither has it. Pick the Outlined style at a weight close to the 2 px stroke.

Icons added on 23 December 2026, all Lucide: the style grid's `map`, `crown`, `mountain`, `chart-area`, `chart-scatter`, `layout-dashboard`, `triangle-right` and `chart-candlestick`; `tent` (Base camp tab and the cards' Parks nearby link), `columns-2` (the compare button) and `printer` (Print trip sheet). The Mountain View button and its `mountain-snow` icon were removed the same day; the Mountain tab and the mini Mountain card open that view.

Paste the icon into the file as inline SVG (nothing loaded from the network) and keep a one-line comment naming the set, the icon and its license.

The tab and home-screen icons (`favicon.ico`, `favicon-32x32.png`, `apple-touch-icon.png`) are the PMR site's own icons, copied unchanged from `postmillennium-MTB/pmr-website`, as in the USA and Canada guides. A link to the GitHub Pages copy shows `apple-touch-icon.png` as its preview picture; a link to postmillenniumrenaissance.com/euro/ shows the site's own share image (`images/share/euro.jpg` in pmr-website).

## License

© 2026 Post Millennium Renaissance. All rights reserved. Patent documents and third-party images are not covered.

Earlier copies: versions of this repository published before this notice were offered under the PolyForm Noncommercial License 1.0.0. Copies already obtained under that license keep the rights it gave them. See `LICENSE`.
