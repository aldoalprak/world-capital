"""Hand-maintained corrections, applied by build.py on top of the downloaded sources.

Edit this file when a source is wrong or unreadable. Each block says what it is for.
Leaders here are FROZEN: build.py prints what the sources currently say for every country
listed in LEADERS, so you can see when an entry needs updating (or can be deleted).
"""

# LEADERS: [title, name] rows that replace the Wikipedia row for that country.
# Used where the Wikipedia table could not be parsed cleanly (juntas, councils, caretakers,
# merged rows) or where a prime minister is worth showing although Wikipedia lists only the president.
# Checked by hand on 6 Dec 2026.
LEADERS = {
 "AND": [["Co-Princes", "Emmanuel Macron & Josep-Lluís Serrano Pentinat"], ["Prime Minister", "Xavier Espot Zamora"]],
 "BLR": [["President", "Alexander Lukashenko"], ["Prime Minister", "Alexander Turchin"]],
 "BOL": [["President", "Rodrigo Paz"]],
 "BIH": [["Presidency (3 members)", "Željka Cvijanović, Denis Bećirović & Darijana Filipović"], ["Chair of the Council of Ministers", "Borjana Krišto"]],
 "BFA": [["Interim President", "Ibrahim Traoré"], ["Interim Prime Minister", "Jean Emmanuel Ouédraogo"]],
 "KHM": [["King", "Norodom Sihamoni"], ["Prime Minister", "Hun Manet"]],
 "CHN": [["President", "Xi Jinping"], ["Premier", "Li Qiang"]],
 "CUB": [["President", "Miguel Díaz-Canel"], ["Prime Minister", "Manuel Marrero Cruz"]],
 "ERI": [["President", "Isaias Afwerki"]],
 "GEO": [["President", "Mikheil Kavelashvili"], ["Prime Minister", "Irakli Kobakhidze"]],
 "GNB": [["Transitional President", "Horta Inta-A Na Man"], ["Prime Minister", "Ilídio Vieira Té"]],
 "HTI": [["President", "Vacant (Council of Ministers acting)"], ["Acting Prime Minister", "Alix Didier Fils-Aimé"]],
 "ISR": [["President", "Isaac Herzog"], ["Caretaker Prime Minister", "Benjamin Netanyahu"]],
 "IRN": [["Supreme Leader", "Mojtaba Khamenei"], ["President", "Masoud Pezeshkian"]],
 "LAO": [["President", "Thongloun Sisoulith"], ["Prime Minister", "Saleumxay Kommasith"]],
 "LBY": [["Chair of the Presidential Council", "Mohamed al-Menfi"], ["Prime Minister", "Abdul Hamid Dbeibeh"]],
 "MDG": [["President", "Michael Randrianirina"], ["Prime Minister", "Mamitiana Rajaonarison"]],
 "MNG": [["Acting President", "Sandagiin Byambatsogt"], ["Prime Minister", "Nyam-Osoryn Uchral"]],
 "NZL": [["King", "Charles III"], ["Caretaker Prime Minister", "Christopher Luxon"]],
 "NER": [["Transitional President", "Abdourahamane Tiani"], ["Prime Minister", "Ali Lamine Zeine"]],
 "PRK": [["President of the State Affairs Commission", "Kim Jong Un"], ["Premier", "Pak Thae-song"]],
 "WSM": [["O le Ao o le Malo (head of state)", "Tuimalealiʻifano Vaʻaletoʻa Sualauvi II"], ["Prime Minister", "Laʻauli Leuatea Schmidt"]],
 "SMR": [["Captains Regent", "Gerardo Giovagnoli & William Casali"], ["Secretary of State for Foreign Affairs", "Luca Beccari"]],
 "SAU": [["King", "Salman bin Abdulaziz"], ["Prime Minister (Crown Prince)", "Mohammed bin Salman"]],
 "SRB": [["Acting President", "Aleksandar Čupić"], ["Prime Minister", "Đuro Macut"]],
 "ESP": [["King", "Felipe VI"], ["Caretaker Prime Minister", "Pedro Sánchez"]],
 "LKA": [["President", "Anura Kumara Dissanayake"], ["Prime Minister", "Harini Amarasuriya"]],
 "SDN": [["Chair of the Sovereignty Council", "Abdel Fattah al-Burhan"], ["Prime Minister", "Kamil Idris"]],
 "CHE": [["President of the Confederation (2026)", "Guy Parmelin"]],
 "TKM": [["President", "Serdar Berdimuhamedow"]],
 "VEN": [["Acting President", "Delcy Rodríguez"]],
 "VNM": [["President", "Tô Lâm"], ["Prime Minister", "Lê Minh Hưng"]],
 "YEM": [["Chair of the Presidential Leadership Council", "Rashad al-Alimi"], ["Prime Minister", "Shaya al-Zindani"]],
 "KOR": [["President", "Lee Jae Myung"], ["Prime Minister", "Han Seong-sook"]],
 "GUY": [["President", "Irfaan Ali"], ["Prime Minister", "Mark Phillips"]],
 "DJI": [["President", "Ismaïl Omar Guelleh"], ["Prime Minister", "Abdoulkader Kamil Mohamed"]],
 "KGZ": [["President", "Sadyr Japarov"], ["Chair of the Cabinet", "Adylbek Kasymaliev"]],
 "MLI": [["President", "Assimi Goïta"], ["Prime Minister", "Abdoulaye Maïga"]],
 "MOZ": [["President", "Daniel Chapo"], ["Prime Minister", "Maria Benvinda Levy"]],
 "NAM": [["President", "Netumbo Nandi-Ndaitwah"], ["Prime Minister", "Elijah Ngurare"]],
 "UGA": [["President", "Yoweri Museveni"], ["Prime Minister", "Robinah Nabbanja"]],
 "SLE": [["President", "Julius Maada Bio"], ["Chief Minister", "David Sengeh"]],
 "BHR": [["King", "Hamad bin Isa Al Khalifa"], ["Prime Minister (Crown Prince)", "Salman bin Hamad Al Khalifa"]],
 "BRN": [["Sultan and Prime Minister", "Hassanal Bolkiah"]],
 "OMN": [["Sultan and Prime Minister", "Haitham bin Tariq"]],
}

# NOTE: one line of context shown under the leader.
NOTE = {
 "CHE": "The seven-member Federal Council is collectively head of state and government; its presidency rotates each year.",
 "VEN": "Nicolás Maduro, held in the United States since January 2026, remains president in name.",
 "TKM": "Former president Gurbanguly Berdimuhamedow, the president's father, chairs the People's Council.",
}

# CURRENCY: replaces the Wikidata list, which often includes historical or sub-units, or lower-case names.
CURRENCY = {
 "ZWE": ["Zimbabwe Gold (ZWG)", "US dollar (USD)"], "NLD": ["Euro (EUR)"], "FRA": ["Euro (EUR)"], "CZE": ["Czech koruna (CZK)"],
 "POL": ["Polish złoty (PLN)"], "LTU": ["Euro (EUR)"], "IRL": ["Euro (EUR)"], "GHA": ["Ghanaian cedi (GHS)"], "CHL": ["Chilean peso (CLP)"],
 "CYP": ["Euro (EUR)"], "KIR": ["Australian dollar (AUD)"], "TUV": ["Australian dollar (AUD)"], "MHL": ["US dollar (USD)"],
 "SLV": ["US dollar (USD)"], "TLS": ["US dollar (USD)"], "HTI": ["Haitian gourde (HTG)"], "PSE": ["Israeli new shekel (ILS)", "Jordanian dinar (JOD)"],
 "VEN": ["Venezuelan bolívar (VES)"], "MEX": ["Mexican peso (MXN)"], "USA": ["US dollar (USD)"], "ECU": ["US dollar (USD)"], "FSM": ["US dollar (USD)"],
 "PLW": ["US dollar (USD)"], "LBR": ["Liberian dollar (LRD)", "US dollar (USD)"], "PAN": ["Panamanian balboa (PAB)", "US dollar (USD)"],
 "LSO": ["Lesotho loti (LSL)", "South African rand (ZAR)"], "NAM": ["Namibian dollar (NAD)", "South African rand (ZAR)"],
 "ZAF": ["South African rand (ZAR)"], "JPN": ["Japanese yen (JPY)"], "CHN": ["Renminbi (CNY)"], "IDN": ["Indonesian rupiah (IDR)"],
 "KOR": ["South Korean won (KRW)"], "ISR": ["Israeli new shekel (ILS)"], "PER": ["Peruvian sol (PEN)"], "ARG": ["Argentine peso (ARS)"],
 "BIH": ["Convertible mark (BAM)"], "ETH": ["Ethiopian birr (ETB)"], "HUN": ["Hungarian forint (HUF)"], "UKR": ["Ukrainian hryvnia (UAH)"],
 "CUB": ["Cuban peso (CUP)"], "SWZ": ["Swazi lilangeni (SZL)", "South African rand (ZAR)"], "BTN": ["Bhutanese ngultrum (BTN)", "Indian rupee (INR)"],
 "NRU": ["Australian dollar (AUD)"], "VUT": ["Vanuatu vatu (VUV)"], "ERI": ["Eritrean nakfa (ERN)"], "GMB": ["Gambian dalasi (GMD)"],
 "MMR": ["Myanmar kyat (MMK)"], "KHM": ["Cambodian riel (KHR)"], "THA": ["Thai baht (THB)"], "AGO": ["Angolan kwanza (AOA)"],
 "BOL": ["Bolivian boliviano (BOB)"], "GTM": ["Guatemalan quetzal (GTQ)"], "MDG": ["Malagasy ariary (MGA)"], "NGA": ["Nigerian naira (NGN)"],
 "PNG": ["Papua New Guinean kina (PGK)"], "SLE": ["Sierra Leonean leone (SLE)"], "AFG": ["Afghan afghani (AFN)"],
 "WSM": ["Samoan tālā (WST)"], "TON": ["Tongan paʻanga (TOP)"], "BLR": ["Belarusian ruble (BYN)"], "MNG": ["Mongolian tögrög (MNT)"],
 "ROU": ["Romanian leu (RON)"], "MDA": ["Moldovan leu (MDL)"], "ALB": ["Albanian lek (ALL)"], "TKM": ["Turkmen manat (TMT)"], "SWE": ["Swedish krona (SEK)"],
}

# Figures the World Bank does not publish (Vatican City estimates).
EXTRA_FIGURES = {"VAT": {"pop": 882, "popY": "2023", "land": 0.49}}
# Countries whose figures come from EXTRA_FIGURES are credited to this source in the page.
EXTRA_SOURCE = {"VAT": "Vatican City State estimates"}
