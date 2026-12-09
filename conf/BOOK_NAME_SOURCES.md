# Book-name sources

GetBible uses the edition and language tables in this directory when building display names. The language registry is [bookNameSources.json](bookNameSources.json). Its values name a table by the part between `books_` and `.json`. Language-only tables use the `lang_` prefix. Where a translation has independently documented spellings, its edition file takes precedence for those books.

## GetBible edition tables

The German and English tables recover the book-number mappings in GetBible’s [v1 archive](https://github.com/getbible/v1/tree/f34a02c4f10d673afbf1b44f0f7e039e9bbc2d3f) and [September 2026 v2 catalog](https://github.com/getbible/v2/tree/ce8469060ff5d493790042b874f331ae12531598). The Elberfelder table supplies the shared German names. Schlachter overrides book 19. Among English editions, KJVA and Tyndale have specific titles that differ from the shared KJV table.

## Edition sources

| Edition | Source for the numbered display names |
| --- | --- |
| `canisius` | The short table-of-contents titles from the [public-domain 1939 Petrus Canisius Bible](https://ebible.org/nld1939/), joined by USFM book identifier. |
| `statenvertalinga` | Edition-specific apocryphal titles from the [DutSVVA OSIS source](https://github.com/Isidore-Guild/statenvertaling/blob/d39d8ee01ca51f27e3e9c50291a96fc32f49b4d2/STVA.xml) and the [Dutch apocrypha index](https://www.statenvertaling.net/apocriefen.html). |
| `chiunl` | All 66 titles from the public-domain [1919 Literary Chinese Union Version contents](https://zh.wikisource.org/w/index.php?oldid=2324237), cited by the SWORD module. The original SWORD tag is `lzh`. |
| `csielizabeth` | Book titles associated with OSIS IDs in the [CrossWire CSlElizabeth 1.5.2 module](https://www.crosswire.org/ftpmirror/pub/sword/packages/rawzip/CSlElizabeth.zip), the 1757 Elizabeth Bible from RusBible.ru. Public domain. |
| `wycliffe` | Book titles associated with OSIS IDs in the [CrossWire Wycliffe 2.4.1 module](https://www.crosswire.org/ftpmirror/pub/sword/packages/rawzip/Wycliffe.zip). The module credits [Wikisource contributors](https://en.wikisource.org/wiki/Bible_(Wycliffe)), the Wesley Center Online and Fedosov. The numbered table is an adaptation distributed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). |
| `modernhebrew` | The NT entries use the matching main titles and long navigation titles from the [Hebrew USFM source](https://ebible.org/Scriptures/heb_usfm.zip). The published GetBible text was checked against the source for Matthew 1 and Revelation 1. |
| `lxx` | Additional Greek book titles from the [Septuagint table of contents, pages 1–2](https://regresandoalabiblia.com/wp-content/uploads/2022/06/biblia-lxx-septuaginta.pdf#page=1), joined to the corresponding GetBible numbers. |
| `gothic` | Nine Gothic-script titles in incipits and subscriptions of the [CrossWire Wulfila 1.0.1 module](https://www.crosswire.org/ftpmirror/pub/sword/packages/rawzip/Wulfila.zip), omitting the surrounding words for beginning or ending. Public domain. Credit [Project Wulfila, University of Antwerp](https://wulfila.be/gothic/) and Wilhelm Streitberg, *Die gotische Bibel*, Heidelberg, Carl Winter, 1919. |
| `peshitta` | Syriac titles for the 1905 British and Foreign Bible Society NT from the [Digital Syriac Corpus TEI records](https://github.com/srophe/syriac-corpus/tree/833adc148cc356a6c70c16f81b22df9188df717a/data/tei). Syriac transcription by George A. Kiraz, TEI encoding by James E. Walters. Titles were keyed by book number with XML whitespace normalized. The title data is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). |

The following edition tables use book titles recorded by the corresponding CrossWire public-domain SWORD modules. For Raguet and the 1881 Gdańska Bible, getBibleSWORD v0.4.0 matched each book-scope title to its OSIS identifier. Raguet preserves the printed text of the title, including historical characters, with ruby pronunciation markup removed. Denmo's headings directly follow their OSIS book milestone and precede chapter 1.

| Edition | Module version | Book titles | Source package |
| --- | --- | ---: | --- |
| Japanese Denmo | 1.1.1 | 13 | [JapDenmo.zip](https://www.crosswire.org/ftpmirror/pub/sword/packages/rawzip/JapDenmo.zip) |
| Japanese Raguet (1910) | 1.0 | 27 | [JapRaguet.zip](https://www.crosswire.org/ftpmirror/pub/sword/packages/rawzip/JapRaguet.zip) |
| Polish Gdańska Bible (1881) | 1.0 | 66 | [PolGdanska.zip](https://www.crosswire.org/ftpmirror/pub/sword/packages/rawzip/PolGdanska.zip) |

## Shared language tables

The following standard-canon language tables use the `default.<OSIS>.long` display names from [OpenBible.info’s preferred book names at e3d85f0c](https://github.com/openbibleinfo/Bible-Passage-Reference-Parser-Languages/tree/e3d85f0c96aef958cab3d23d13d14fad8d6ac3d9/book_names/preferred). The files are named `books_lang_<tag>.json`. The JSON keys use existing GetBible book numbers. Entries absent from a source remain available for fallback. The import covers GetBible books 1–66 because several source files give English placeholders for deuterocanonical titles.

| GetBible table | Upstream ISO 639-3 file |
| --- | --- |
| chr | chr |
| gd | gla |
| gv | glv |
| ja | jpn |
| lv | lvs |
| mg | plt |
| mn | khk |
| nd | nde |
| nn | nno |
| pl | pol |
| pon | pon |
| ppk | ppk |
| prs | prs |
| rmq | rmq |
| sn | sna |
| sq | sqi |
| sr | srp |
| tpi | tpi |
| tsg | tsg |

For the current Malagasy, Mongolian, and Latvian editions the tables use Plateau Malagasy, Cyrillic Halh Mongolian, and Standard Latvian respectively. The Serbian editions use Cyrillic. All 27 Cherokee titles use traditional uppercase syllabary. After case normalization all 27 match the [published Cherokee New Testament book headings](https://luna.dbs.org/bibles/CHRCNT/pdf/index.html). The Ndebele table selects full forms from the [same MIT-licensed recognized book-name data](https://github.com/openbibleinfo/Bible-Passage-Reference-Parser-Languages/blob/e3d85f0c96aef958cab3d23d13d14fad8d6ac3d9/book_names/all/nde.yaml). All 66 selected forms were confirmed against the navigation titles of the [isiNdebele Bible](https://ebible.org/bible/details.php?id=nde), ignoring case. This avoids the abbreviations in several preferred-long entries. The Cherokee, Uma, and Tausug source tables cover the New Testament. The Caló source covers Luke. A table describes display names only and does not establish which books an edition contains.

## OpenBible.info MIT license

Copyright (c) 2026 Stephen Smith

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

## Malayalam

`books_mal1910.json` uses the book navigation title (`\toc2`) from the [66 USFM files of Sathyavedapusthakam 1910](https://github.com/tfbf/sathyavedapusthakam/tree/5f0f30ea9726c419d4b5ee53aaab93ff3480a98d/usfm). Each source file identifies the text as public domain and credits the 2015 TFBF Volunteers digitization. The SWORD module identifies this exact source. It currently reports `mlf`; the edition-specific lookup selects Malayalam without assigning that unrelated ISO language code to Malayalam.

## Potawatomi

The [Smithsonian catalog of the 1844 Lykins printing](https://www.si.edu/object/siris_sil_570861) records the short title `Mrto` for Matthew. The [Digital Bible Society catalog](https://arc.dbs.org/data/scripture/POTL44/index.html) identifies the same public-domain translation and links the SWORD module. The original bilingual title page names Acts of the Apostles as `Katotmoat Nwakanhik`, as transcribed in [Pilling’s 1891 bibliography, page 321](https://archive.org/details/bibliographyofal00pill/page/321/mode/1up) and independently by the [University of Kentucky Libraries from its original copy, page 91](https://uknowledge.uky.edu/kentucky-review/vol11/iss3/7/). Both published books are represented.

## Burmese

`books_judson.json` uses the 66 short table-of-contents titles (`\toc2`) from the [public-domain Judson Burmese Bible USFM](https://ebible.org/Scriptures/myajvb_usfm.zip), matched to GetBible numbers by USFM identifier. Adoniram Judson is the translator. [eBible’s edition record](https://ebible.org/find/details.php?id=myajvb) calls its text the 1840 Judson version. The [Digital Bible Society 1835 Judson book index](https://luna.dbs.org/bibles/MYABJB/pdf/index.html) also lists the book titles. This table supplies the shared Burmese names.

`books_burcbcm.json` records the 29 book titles in the [CrossWire BurCBCM 1.2.1 module](https://www.crosswire.org/ftpmirror/pub/sword/packages/rawzip/BurCBCM.zip), published by the Episcopal Commission for Biblical Apostolate of the Catholic Bishops’ Conference of Myanmar. The titles are the Burmese `x-usfm-toc1` metadata associated with each OSIS book ID. Each agrees with the book’s level-one main heading. Leading byte-order marks were removed. The edition contains Psalms, Proverbs and the New Testament. The module credits the [Myanmar source project](https://git.crosswire.org/cyrille/myanmar) and describes the text as copyrighted with permission granted to CrossWire. The table includes only book names.

## Finnish deuterocanonical books

The 12 edition-specific titles added to each Finnish table come from the published modules [FinBiblia](https://www.crosswire.org/ftpmirror/pub/sword/packages/rawzip/FinBiblia.zip) (SHA-256 `d0ffb25568548226ca17809063d93228dcd424e6f899c92be7d7b10b1d9674d5`) and [FinPR](https://www.crosswire.org/ftpmirror/pub/sword/packages/rawzip/FinPR.zip) (SHA-256 `a568258b7c809c1ad1c5dc7b3bdb7141d99c643919c77762488e0c83c0009314`). Both modules declare the text public domain. Each title was checked against the OSIS book opening and cased for navigation. FinBiblia has book-level `main` headings. FinPR has `x-ms` headings. Book 71 represents their `EsthGr` identity. Book 78 combines the Bel and Dragon stories. FinBiblia heads them separately, so its combined display name uses the attested Finnish `Bel ja lohikäärme` from [the Finnish preferred-name table](https://github.com/openbibleinfo/Bible-Passage-Reference-Parser-Languages/blob/e3d85f0c96aef958cab3d23d13d14fad8d6ac3d9/book_names/preferred/fin.yaml). FinPR contains the combined title `BEEL JA LOHIKÄÄRME` after the separate heading `BAABELIN BEEL`.

## English deuterocanonical books

The 14 KJVA and seven Douay–Rheims deuterocanonical display names use their exact numeric entries in the published [KJVA](https://github.com/getbible/v2/blob/ce8469060ff5d493790042b874f331ae12531598/kjva/books.json) and [Douay–Rheims](https://github.com/getbible/v2/blob/ce8469060ff5d493790042b874f331ae12531598/douayrheims/books.json) GetBible indexes on 8 September 2026. Every one of those names is identical in the 1 October 2026 index. The Douay–Rheims module's credited [Challoner source](https://sacredbible.org/challoner/index.htm) also uses those seven navigation names. The [upstream KJVA module](https://www.crosswire.org/ftpmirror/pub/sword/packages/rawzip/KJVA.zip) uses shortened forms for some, including “Bel” for the book GetBible has consistently displayed as “Bel and the Dragon”. The existing GetBible display names retain compatibility across both API versions.
