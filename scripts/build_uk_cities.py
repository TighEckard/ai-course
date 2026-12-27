#!/usr/bin/env python3
"""Builds /ai-classes/<slug>/ pages for United Kingdom towns and cities (pop >= 50k) from GeoNames data (pip geonamescache).
Usage: python3 -I scripts/build_uk_cities.py GB [limit]. Idempotent; never touches existing pages except sitemap.xml append.
Each page gets real local data: population, region, time zone, class times converted to local time, nearby cities by distance."""
import re, os, sys, math, html, datetime, unicodedata
from zoneinfo import ZoneInfo
import geonamescache
e=lambda x:html.escape(x,quote=True)
CC=sys.argv[1]; LIMIT=int(sys.argv[2]) if len(sys.argv)>2 else 10**6; FORCE='--force' in sys.argv
CFG={'GB':dict(name='United Kingdom',slug='uk',price='US$46 a month (roughly 35 to 37 pounds, depending on the exchange rate)',
  regions={'ENG':('England','eng'),'SCT':('Scotland','sct'),'WLS':('Wales','wls'),'NIR':('Northern Ireland','nir')},
  scams=[('Parcel and delivery texts.','A text says a Royal Mail, Evri or DPD parcel is held and asks for a small fee. Do not tap the link. Go to the carrier website yourself, and forward the text to 7726 (free) so your network can block it.'),('Fake HMRC or bank calls.','Someone says HMRC is about to take action, or that your bank account is unsafe and you must move money. Real banks and HMRC never ask you to transfer money to a "safe account". Hang up and ring 159 or the number on your bank card.'),('"Hi Mum" messages.','A WhatsApp or text from an unknown number claims to be your child with a new phone and needs money now. Ring your child on the number you already have before sending anything.'),('Courier fraud.','A caller says they are from the police or your bank and that a courier will collect your cards or cash to "keep them safe". Police and banks never do this. Hang up, wait a few minutes, and ring 101 or your bank from a different phone if you can.'),('TV Licensing emails.','An email says your TV Licence has expired or a payment failed and links to a form. Check your licence only on the official tvlicensing.co.uk site, typed in yourself.'),('Fake AI voices.','Scammers can copy a voice from a short clip. If a call sounds like someone you know but asks for money, call them back on a number you trust and agree a family code word.')],
  help=[('Report scams.','Forward scam texts to 7726 and suspicious emails to report@phishing.gov.uk. If you have lost money, tell your bank straight away.'),('Public library.','Public libraries across the UK offer free computer access and help. Ask at the front desk what is on near {c}.')])}
cfg=CFG[CC]
NATION={'eng':dict(health='the NHS (through the NHS App and your GP surgery)',reg='the DVLA (for driving licences and vehicle tax)',cons='Citizens Advice',txt='texts and emails pretending to be from the NHS, DVLA or HMRC',age=('Age UK','0800 678 1602','Age UK advice line'),police='Report fraud to your local police on 101, or 999 if someone is in danger or the crime is happening now.'),
'sct':dict(health='NHS Scotland',reg='the DVLA (for driving licences and vehicle tax)',cons='Advice Direct Scotland (consumer advice)',txt='texts and emails pretending to be from NHS Scotland, the DVLA or HMRC',age=('Age Scotland','0800 12 44 222','Age Scotland helpline'),police='In Scotland, report fraud to Police Scotland by calling 101, or 999 in an emergency.'),
'wls':dict(health='NHS Wales',reg='the DVLA (for driving licences and vehicle tax)',cons='Citizens Advice Cymru',txt='texts and emails pretending to be from NHS Wales, the DVLA or HMRC',age=('Age Cymru','0300 303 44 98','Age Cymru advice line'),police='Report fraud to your local police on 101, or 999 if someone is in danger or the crime is happening now.'),
'nir':dict(health='Health and Social Care (HSC) in Northern Ireland',reg='the Driver and Vehicle Agency, or DVA (for driving licences and vehicle tax)',cons='Consumerline (Consumer Council NI)',txt='texts and emails pretending to be from HSC, the DVA or HMRC',age=('Age NI','0808 808 7575','Age NI advice line'),police='Report fraud to the Police Service of Northern Ireland on 101, or 999 in an emergency.')}
CONS={'eng':('Citizens Advice runs a free consumer service on 0808 223 1133 and an advice website at <a href="https://www.citizensadvice.org.uk/" rel="noopener">citizensadvice.org.uk</a>.'),'wls':('Citizens Advice runs a free consumer service on 0808 223 1133 (Welsh language line 0808 223 1144) and an advice website at <a href="https://www.citizensadvice.org.uk/wales/" rel="noopener">citizensadvice.org.uk/wales</a>.'),'sct':('Advice Direct Scotland gives free consumer advice on 0808 800 9060 and online at <a href="https://www.consumeradvice.scot/" rel="noopener">consumeradvice.scot</a>.'),'nir':('Consumerline, run by the Consumer Council, gives free advice on 0300 123 6262.')}
FRAUD={'eng':'Action Fraud (the national fraud reporting centre for England, Wales and Northern Ireland) takes reports on 0300 123 2040 or at actionfraud.police.uk.','wls':'Action Fraud (the national fraud reporting centre for England, Wales and Northern Ireland) takes reports on 0300 123 2040 or at actionfraud.police.uk.','nir':'Action Fraud (the national fraud reporting centre for England, Wales and Northern Ireland) takes reports on 0300 123 2040 or at actionfraud.police.uk.','sct':'Scams in Scotland are reported to Police Scotland on 101, not to Action Fraud.'}
BLOCK={'Brent','Islington','Archway','Bexley','Barking','Sutton','Croydon','Ilford','Enfield Town','Harrow','Tottenham','Saint Peters','City of Westminster','Mendip','Dagenham','Walthamstow'}  # London boroughs and districts, not towns
NOTES={
'winchester-uk':'Winchester is a Hampshire cathedral city that was the ancient capital of Wessex and, for a time, of England.',
'durham-uk':'Durham is a university city in the north-east of England whose cathedral and castle together form a World Heritage Site.',
'lancaster-uk':'Lancaster is a Lancashire city on the River Lune, with a medieval castle and a university.',
'salisbury-uk':'Salisbury is a Wiltshire cathedral city whose cathedral has the tallest church spire in the UK, and it is the nearest city to Stonehenge.',
'chichester-uk':'Chichester is a West Sussex cathedral city close to the south coast, with a well-known festival theatre.',
'windsor-uk':'Windsor is a Berkshire town best known for Windsor Castle, a royal residence beside the River Thames.',
'stratford-upon-avon-uk':'Stratford-upon-Avon is a Warwickshire market town on the River Avon and the birthplace of William Shakespeare.',
'warwick-uk':'Warwick is a Warwickshire county town with a medieval castle above the River Avon.',
'lichfield-uk':'Lichfield is a Staffordshire cathedral city with three spires, and it was the birthplace of Samuel Johnson.',
'beverley-uk':'Beverley is an East Yorkshire market town with a large medieval minster.',
'bury-st-edmunds-uk':'Bury St Edmunds is a Suffolk market town built around the ruins of a medieval abbey.',
'king-s-lynn-uk':'King\'s Lynn is a Norfolk port town on the River Great Ouse near the Wash, with a long trading history.',
'boston-uk':'Boston is a Lincolnshire market town and port on the River Witham, known for the tall tower of St Botolph\'s church, nicknamed the Boston Stump.',
'grantham-uk':'Grantham is a Lincolnshire market town where Sir Isaac Newton went to school and Margaret Thatcher was born.',
'abingdon-uk':'Abingdon is an Oxfordshire market town on the River Thames, often described as one of the oldest continuously inhabited towns in England.',
'banbury-uk':'Banbury is an Oxfordshire market town known from the nursery rhyme about Banbury Cross.',
'dover-uk':'Dover is a Kent port town on the English Channel, famous for its white cliffs and its castle, and for ferries to France.',
'falmouth-uk':'Falmouth is a Cornish port town on a large natural harbour, with Pendennis Castle at the harbour mouth.',
'barnstaple-uk':'Barnstaple is the main market town of North Devon, on the River Taw.',
'inverness-uk':'Inverness is the main city of the Scottish Highlands, on the River Ness near Loch Ness.',
'perth-uk':'Perth is a Scottish city on the River Tay and a gateway to the Highlands.',
'stirling-uk':'Stirling is a Scottish city with a major medieval castle and the Wallace Monument, and it is home to the University of Stirling.',
'dumfries-uk':'Dumfries is the main town of south-west Scotland, where the poet Robert Burns spent his last years.',
'falkirk-uk':'Falkirk is a Scottish town between Edinburgh and Glasgow, near the Falkirk Wheel boat lift and the Kelpies horse-head sculptures.',
'caerphilly-uk':'Caerphilly is a South Wales town built around Caerphilly Castle, one of the largest castles in Britain.',
'merthyr-tydfil-uk':'Merthyr Tydfil is a South Wales town that grew around the iron industry in the Industrial Revolution.',
'llanelli-uk':'Llanelli is a Carmarthenshire town on the Loughor estuary and the home of the Scarlets rugby team.',
'pontypridd-uk':'Pontypridd is a South Wales town where the Taff and Rhondda rivers meet.',
}
NOTES.update({
'basildon-uk':'Basildon is an Essex town designated as a new town after the Second World War to house people from London.',
'basingstoke-uk':'Basingstoke is a Hampshire town that grew rapidly as a London overspill town in the 1960s and 1970s.',
'bedford-uk':'Bedford is the county town of Bedfordshire, on the River Great Ouse, where John Bunyan wrote The Pilgrim\'s Progress.',
'blackburn-uk':'Blackburn is a Lancashire town that grew as a centre of cotton weaving during the Industrial Revolution.',
'blackpool-uk':'Blackpool is a Lancashire seaside resort known for Blackpool Tower, the Pleasure Beach and its autumn illuminations.',
'bolton-uk':'Bolton is a Greater Manchester town with a cotton-spinning past, and it was the home of Samuel Crompton, who invented the spinning mule.',
'burnley-uk':'Burnley is a Lancashire mill town on the edge of the Pennines and home to Burnley Football Club.',
'burton-upon-trent-uk':'Burton upon Trent is a Staffordshire town famous for brewing, and it is where Marmite is made.',
'cambridge-uk':'Cambridge is a university city on the River Cam, home to one of the oldest universities in the world.',
'chelmsford-uk':'Chelmsford is the county town of Essex and was given city status in 2012.',
'cheltenham-uk':'Cheltenham is a Gloucestershire spa town with Regency architecture, known for the Cheltenham Festival horse racing.',
'chesterfield-uk':'Chesterfield is a Derbyshire market town known for the twisted spire of its parish church.',
'colchester-uk':'Colchester is an Essex city that was the first Roman capital of Britain, and it has the oldest Norman castle keep in the country.',
'crawley-uk':'Crawley is a West Sussex new town beside Gatwick Airport.',
'doncaster-uk':'Doncaster is a South Yorkshire town with a railway engineering history, and its racecourse hosts the St Leger.',
'dundee-uk':'Dundee is a Scottish city on the Firth of Tay, home to V&A Dundee and the Antarctic ship RRS Discovery.',
'eastbourne-uk':'Eastbourne is an East Sussex seaside resort close to the chalk cliffs of Beachy Head.',
'exeter-uk':'Exeter is the Devon county city, on the River Exe, with a medieval cathedral and a university.',
'gloucester-uk':'Gloucester is a cathedral city on the River Severn with a historic docks area.',
'high-wycombe-uk':'High Wycombe is a Buckinghamshire town in the Chiltern Hills, historically known for chair making.',
'huddersfield-uk':'Huddersfield is a West Yorkshire town with a textile history, and rugby league was founded at the town\'s George Hotel in 1895.',
'lincoln-uk':'Lincoln is a cathedral city built on a hill, with a castle that holds a copy of Magna Carta.',
'maidstone-uk':'Maidstone is the county town of Kent, on the River Medway.',
'middlesbrough-uk':'Middlesbrough is a Tees Valley town on the River Tees, known for the Transporter Bridge.',
'newcastle-under-lyme-uk':'Newcastle-under-Lyme is a Staffordshire market town next to Stoke-on-Trent. It is a different place from Newcastle upon Tyne in the north-east.',
'norwich-uk':'Norwich is a Norfolk cathedral city with a medieval castle and one of the best preserved medieval street layouts in England.',
'poole-uk':'Poole is a Dorset town around Poole Harbour, one of the largest natural harbours in the world, with Brownsea Island at its mouth.',
'rotherham-uk':'Rotherham is a South Yorkshire town with a steelmaking past, on the River Don.',
'salford-uk':'Salford is a Greater Manchester city next to Manchester, home to MediaCityUK and The Lowry arts centre.',
'solihull-uk':'Solihull is a West Midlands borough south-east of Birmingham, and Birmingham Airport and the NEC are in the borough.',
'stockport-uk':'Stockport is a Greater Manchester town known for its large railway viaduct across the River Mersey.',
'sutton-coldfield-uk':'Sutton Coldfield is a town in the north of Birmingham, next to the large nature reserve of Sutton Park.',
'wakefield-uk':'Wakefield is a West Yorkshire cathedral city and the home of The Hepworth Wakefield art gallery.',
'watford-uk':'Watford is a Hertfordshire town north-west of London, close to the Warner Bros. Studio Tour at Leavesden.',
})
NOTES.update({
'worthing-uk':'Worthing is a West Sussex seaside town with a Victorian pier and a long, flat shingle beach, popular with retired residents and day visitors from Brighton.',
'woking-uk':'Woking is a Surrey commuter town on the Basingstoke Canal, and its Shah Jahan Mosque, built in 1889, was the first purpose-built mosque in Britain.',
'worcester-uk':'Worcester is a cathedral city on the River Severn, the home of Worcestershire sauce and the site of the final battle of the English Civil War in 1651.',
'bath-uk':'Bath is a Somerset city known for its Roman baths and Georgian crescents, and the whole city is a World Heritage Site.',
'rochdale-uk':'Rochdale is a Greater Manchester town on the edge of the Pennines, and it is where the Rochdale Pioneers opened the first modern co-operative shop in 1844.',
'hemel-hempstead-uk':'Hemel Hempstead is a Hertfordshire town designated as a new town in 1947, with the Gade valley and the Grand Union Canal running through it.',
'harlow-uk':'Harlow is an Essex new town designated in 1947, known for its public sculptures and its original post-war town centre.',
'hastings-uk':'Hastings is an East Sussex seaside town with a working fishing fleet launched from the beach and a historic Old Town, and the 1066 battle was fought at nearby Battle.',
'darlington-uk':'Darlington is a County Durham town that was the end of the Stockton and Darlington Railway, the first public steam passenger railway, which opened in 1825.',
'southport-uk':'Southport is a Merseyside seaside town known for Lord Street, its tree-lined boulevard of shops, and for one of the longest piers in the country.',
'chester-uk':'Chester is a Cheshire city with Roman walls that can still be walked all the way round, a cathedral, and a medieval shopping area called the Rows.',
'harrogate-uk':'Harrogate is a North Yorkshire spa town known for its mineral springs, the Royal Pump Room, and its flower shows.',
'hartlepool-uk':'Hartlepool is a County Durham port town on the North Sea coast, home to the museum ship HMS Trincomalee, one of the oldest warships still afloat.',
'grimsby-uk':'Grimsby is a port town on the Humber estuary in Lincolnshire, once home to one of the largest fishing fleets in the world.',
'st-albans-uk':'St Albans is a Hertfordshire cathedral city built beside the Roman town of Verulamium, and it has a well-known street market.',
'weston-super-mare-uk':'Weston-super-Mare is a Somerset seaside resort on the Bristol Channel, with a Grand Pier and a very wide sandy beach with big tides.',
'halifax-uk':'Halifax is a West Yorkshire town in the Calder valley, known for the Piece Hall, a Georgian cloth hall, and for the Halifax building society.',
'carlisle-uk':'Carlisle is a Cumbrian border city with a medieval castle, close to the line of Hadrian\'s Wall and the Scottish border.',
'shrewsbury-uk':'Shrewsbury is the county town of Shropshire, set in a loop of the River Severn, with many timber-framed buildings, and it was the birthplace of Charles Darwin.',
'derry-uk':'Derry, also called Londonderry, is a Northern Ireland city on the River Foyle with complete 17th-century walls, and the Peace Bridge links the two sides of the river.',
'paisley-uk':'Paisley is the largest town in Renfrewshire, a short train ride from Glasgow, and gave its name to the paisley pattern once woven there.',
'east-kilbride-uk':'East Kilbride is a South Lanarkshire town that became Scotland\'s first new town in 1947.',
'guildford-uk':'Guildford is a Surrey county town on the River Wey, with a steep cobbled High Street, a castle keep and a university.',
'canterbury-uk':'Canterbury is a Kent cathedral city and the seat of the Archbishop of Canterbury, with a World Heritage Site that includes its cathedral and St Augustine\'s Abbey.',
'taunton-uk':'Taunton is the county town of Somerset, home to Somerset County Cricket Club and the Somerset Heritage Centre.',
'hereford-uk':'Hereford is a cathedral city on the River Wye, home to the Mappa Mundi, a medieval map of the world, and to a long cider-making tradition.',
'wrexham-uk':'Wrexham is the largest settlement in north Wales, was given city status in 2022, and is home to Wrexham AFC, the oldest football club in Wales and one of the oldest in the world.',
'maidenhead-uk':'Maidenhead is a Berkshire town on the River Thames, known for the Maidenhead Railway Bridge designed by Brunel, which has some of the flattest brick arches ever built.',
'royal-tunbridge-wells-uk':'Royal Tunbridge Wells is a Kent spa town known for the Pantiles, a colonnaded Georgian walkway beside the old chalybeate spring.',
'scarborough-uk':'Scarborough is a North Yorkshire seaside resort with two bays, a castle on the headland, and a claim to be Britain\'s first seaside resort.',
'dunfermline-uk':'Dunfermline is a Fife city that was once the capital of Scotland, with a ruined abbey, and it was the birthplace of Andrew Carnegie.',
'kirkcaldy-uk':'Kirkcaldy is a Fife town on the Firth of Forth known as the Lang Toun for its long seafront, and it was the birthplace of the economist Adam Smith.',
'ayr-uk':'Ayr is the main town of Ayrshire on the Firth of Clyde, a few miles from Alloway, where the poet Robert Burns was born.',
'livingston-uk':'Livingston is a West Lothian new town designated in 1962, between Edinburgh and Glasgow.',
'bangor-uk':'Bangor is a seaside town in County Down, Northern Ireland, on Belfast Lough, with a large marina and a seafront promenade.',
'lisburn-uk':'Lisburn is a Northern Ireland city on the River Lagan, given city status in 2002, with a long history in linen making and a linen museum.',
'barry-uk':'Barry is a Vale of Glamorgan seaside town in south Wales, best known for Barry Island and its funfair.',
'stevenage-uk':'Stevenage is a Hertfordshire town that in 1946 became the first new town designated in Britain.',
})
NOTES.update({
'nuneaton-uk':'Nuneaton is a Warwickshire market town that the novelist George Eliot, who was born on the nearby Arbury estate, used as the model for the setting of several of her books.',
'redditch-uk':'Redditch is a Worcestershire town designated as a new town in 1964, historically the world centre of needle making, with the Forge Mill Needle Museum telling that story.',
'south-shields-uk':'South Shields is a seaside town at the mouth of the River Tyne in Tyne and Wear, with the remains of the Roman fort of Arbeia and a long sandy beach at Sandhaven.',
'tamworth-uk':'Tamworth is a Staffordshire town that was a capital of the Anglo-Saxon kingdom of Mercia, and it has a Norman castle in the town centre.',
'gosport-uk':'Gosport is a Hampshire town on the western side of Portsmouth Harbour, linked to Portsmouth by a short ferry, and it is home to the Royal Navy Submarine Museum.',
'stockton-on-tees-uk':'Stockton-on-Tees is a Teesside town on the River Tees, where the Stockton and Darlington Railway began in 1825, and its High Street is one of the widest in the country.',
'rugby-uk':'Rugby is a Warwickshire market town best known for Rugby School, where the game of rugby football is said to have originated in the early 1800s.',
'gateshead-uk':'Gateshead is a Tyne and Wear town on the south bank of the River Tyne, home to the Angel of the North sculpture, the Baltic art gallery and the Sage concert hall.',
'crewe-uk':'Crewe is a Cheshire town that grew around its railway junction and works, and it is still home to the Bentley car factory.',
'aylesbury-uk':'Aylesbury is the county town of Buckinghamshire, known for its Market Square, the Bucks County Museum, and the Aylesbury duck, and Waddesdon Manor is a short drive away.',
'lowestoft-uk':'Lowestoft is a Suffolk port and seaside town, and Ness Point there is the most easterly point in the United Kingdom.',
'stafford-uk':'Stafford is the county town of Staffordshire, with a ruined Norman-style castle on a hill above the town and a long history of shoemaking.',
'torquay-uk':'Torquay is a Devon seaside resort on the English Riviera, with a palm-lined harbour, and it was the birthplace of the crime writer Agatha Christie.',
'folkestone-uk':'Folkestone is a Kent port town on the English Channel, with a restored Harbour Arm, the Leas clifftop promenade, and the Channel Tunnel terminal nearby.',
'loughborough-uk':"Loughborough is a Leicestershire market town with a university known for sport, and Taylor's Bell Foundry there cast Great Paul, the bell of St Paul's Cathedral.",
'great-yarmouth-uk':'Great Yarmouth is a Norfolk seaside resort with a Golden Mile of attractions, a long sandy beach and a Pleasure Beach, close to the Norfolk Broads.',
'margate-uk':'Margate is a Kent seaside town with a wide sandy bay, the Dreamland amusement park and the Turner Contemporary gallery, which stands on the site where the painter J. M. W. Turner once stayed.',
'bury-uk':'Bury is a Greater Manchester town best known for Bury Market, a large traditional market, and for its black pudding.',
'macclesfield-uk':'Macclesfield is a Cheshire town on the edge of the Peak District that was once a major centre of silk making, and its Silk Museum tells that history.',
'weymouth-uk':'Weymouth is a Dorset seaside resort with a sandy bay and a Georgian esplanade, at the eastern end of the Jurassic Coast, and it hosted the sailing events of the 2012 Olympics.',
'horsham-uk':'Horsham is a West Sussex market town with an old central square called the Carfax, and the poet Percy Bysshe Shelley was born at Field Place nearby.',
'royal-leamington-spa-uk':'Royal Leamington Spa is a Warwickshire spa town known for its Regency architecture, the Pump Rooms and the Jephson Gardens.',
'yeovil-uk':'Yeovil is a Somerset town with a long history of glove making and a leading helicopter and aerospace industry.',
'keighley-uk':'Keighley is a West Yorkshire town where the preserved Keighley and Worth Valley Railway starts, with the Brontë village of Haworth a few miles up the valley.',
'altrincham-uk':'Altrincham is a Greater Manchester market town with an award-winning food market in a restored market hall, on the Metrolink tram line.',
'cwmbran-uk':'Cwmbran is a Torfaen town in south Wales that was designated as a new town in 1949 and is one of the largest towns in the south Wales valleys.',
'kilmarnock-uk':"Kilmarnock is the largest town in East Ayrshire, where Robert Burns's first book of poems, the Kilmarnock Edition, was printed in 1786, and where Johnnie Walker whisky began.",
'hamilton-uk':'Hamilton is the main town of South Lanarkshire, home to the Hamilton Mausoleum, which is known for having one of the longest echoes of any building in the world.',
'cumbernauld-uk':'Cumbernauld is a North Lanarkshire town designated as a new town in 1955, with a stretch of the Roman Antonine Wall nearby.',
'greenock-uk':'Greenock is the main town of Inverclyde, on the south bank of the Firth of Clyde, with a long shipbuilding history, and it was the birthplace of the engineer James Watt.',
'kidderminster-uk':"Kidderminster is a Worcestershire town on the River Stour that was long famous for carpet making, and it is the home of the Severn Valley Railway's northern terminus.",
'barrow-in-furness-uk':'Barrow-in-Furness is a Cumbrian town at the end of the Furness peninsula, long known for shipbuilding, including submarines, and for the ruins of Furness Abbey nearby.',
})
NOTES.update({
'scunthorpe-uk':'Scunthorpe is a North Lincolnshire town that grew around its steelworks after iron ore was found there in the 1860s, and it is still one of the best-known steel towns in England.',
'bracknell-uk':'Bracknell is a Berkshire town that was designated as a new town in 1949 and has grown into a business and shopping centre on the edge of Windsor Great Park and the Thames Valley.',
'barnsley-uk':'Barnsley is a South Yorkshire market town with a long coal-mining history, and its large covered market and the Cannon Hall Museum and parkland nearby are popular with visitors.',
'corby-uk':'Corby is a Northamptonshire town that was designated as a new town in 1950 around its steelworks, and many Scottish steelworkers moved there, so it still holds its own Highland Gathering.',
'paignton-uk':'Paignton is a Devon seaside town on the English Riviera, with a sandy beach, a Victorian pier and Paignton Zoo, and the Dartmouth Steam Railway starts there.',
'widnes-uk':'Widnes is a Halton town on the north bank of the River Mersey with a history in the chemical industry, and the Mersey Gateway Bridge now links it with Runcorn.',
'runcorn-uk':'Runcorn is a Cheshire town on the south bank of the River Mersey that was designated as a new town in 1964, and Norton Priory Museum and Gardens is on its edge.',
'dewsbury-uk':'Dewsbury is a West Yorkshire town in the old heavy woollen district, known for recycling wool into cloth, and its Minster dates back to Anglo-Saxon times.',
'stroud-uk':'Stroud is a Gloucestershire market town in the Cotswolds, once a centre of the wool cloth trade, and it is known for its weekly farmers market.',
'kettering-uk':'Kettering is a Northamptonshire town whose boot and shoe trade shaped its growth, and it is home to the Alfred East Art Gallery and Wicksteed Park, one of the oldest leisure parks in the country.',
'gravesend-uk':'Gravesend is a Kent town on the south bank of the Thames, where Pocahontas was buried in 1617 at St George\'s Church, and a foot ferry still crosses the river to Tilbury.',
'eastleigh-uk':'Eastleigh is a Hampshire town that grew around its railway works, and Southampton Airport is located there.',
'dartford-uk':'Dartford is a Kent town beside the Dartford Crossing over the Thames, and it was the home town of Mick Jagger and Keith Richards of the Rolling Stones.',
'morecambe-uk':'Morecambe is a Lancashire seaside town on Morecambe Bay, with a statue of the comedian Eric Morecambe on the promenade and the Art Deco Midland Hotel.',
'bridgend-uk':'Bridgend is a county borough town in south Wales, with the ruined Newcastle Castle and a large designer outlet, and Ogmore Castle and the Glamorgan Heritage Coast are close by.',
'neath-uk':'Neath is a town in Neath Port Talbot in south Wales, with the ruins of Neath Abbey and the remains of the Roman fort of Nidum, and waterfall country starts a short way up the valley.',
'northwich-uk':'Northwich is a Cheshire town built on the salt industry, and the Anderton Boat Lift, which lifts boats between two waterways, is just outside the town.',
'bexhill-on-sea-uk':'Bexhill-on-Sea is an East Sussex seaside town with the modernist De La Warr Pavilion, and it hosted some of the first motor races in Britain in 1902.',
'ashton-under-lyne-uk':'Ashton-under-Lyne is the main town of Tameside in Greater Manchester, with a large market hall and the Portland Basin Museum beside the canal.',
'newark-on-trent-uk':'Newark-on-Trent is a Nottinghamshire market town on the River Trent, where King John died at Newark Castle in 1216, and it hosts large antiques fairs.',
'bridgwater-uk':'Bridgwater is a Somerset town on the River Parrett, known for its Guy Fawkes Carnival each November, which is one of the largest illuminated carnivals in the world.',
'chippenham-uk':'Chippenham is a Wiltshire market town on the River Avon that the Great Western Railway reached in 1841, and Lacock Abbey and village are just south of it.',
'trowbridge-uk':'Trowbridge is the county town of Wiltshire, once a centre of the West of England woollen cloth trade, and the Kennet and Avon Canal passes nearby.',
'aldershot-uk':'Aldershot is a Hampshire town known as the Home of the British Army, and the Aldershot Military Museum tells the story of the garrison.',
'cleethorpes-uk':'Cleethorpes is a seaside resort in North East Lincolnshire on the Humber estuary, with a long sandy beach, a pier and the Cleethorpes Coast Light Railway.',
'glenrothes-uk':'Glenrothes is a Fife town designated as a new town in 1948, and it is the administrative centre of Fife with Riverside Park at its heart.',
'airdrie-uk':'Airdrie is a North Lanarkshire town with a public library and observatory dating from the 1890s, and it grew with local coal and iron.',
'coatbridge-uk':'Coatbridge is a North Lanarkshire town known as the iron burgh, and the Summerlee Museum of Scottish Industrial Life stands on the site of old ironworks.',
'motherwell-uk':'Motherwell is the main town of North Lanarkshire, long known for its steelworks, and it has Dalzell Estate and the Motherwell Heritage Centre.',
'irvine-uk':'Irvine is a North Ayrshire coastal town designated as a new town in 1966, with the Scottish Maritime Museum in the harbour and Eglinton Country Park nearby.',
})
NOTES.update({
'west-bromwich-uk':'West Bromwich is a Sandwell town in the West Midlands, home of West Bromwich Albion at The Hawthorns, and Oak House, a timber-framed manor house, is a short way from the centre.',
'gillingham-uk':"Gillingham is a Medway town in Kent, home of Gillingham Football Club at Priestfield and of the Royal Engineers Museum, and it sits right next to Chatham's historic dockyard.",
'chatham-uk':'Chatham is a Medway town in Kent whose Royal Navy dockyard built ships for about four hundred years, and Chatham Historic Dockyard is now a museum open to visitors.',
'cannock-uk':'Cannock is a Staffordshire town on the edge of Cannock Chase, a large area of heath and forest designated an Area of Outstanding Natural Beauty.',
'hove-uk':'Hove is the seaside neighbour of Brighton, in the city of Brighton and Hove, known for its wide seafront lawns, rows of colourful beach huts and the Hove Museum.',
'washington-uk':"Washington is a Tyne and Wear town designated as a new town in 1964, and Washington Old Hall nearby was the ancestral home of George Washington's family.",
'bognor-regis-uk':'Bognor Regis is a West Sussex seaside town that gained the name Regis after King George V recovered there in 1929, and it hosts the Bognor Birdman flying festival.',
'ashford-uk':'Ashford is a Kent town with a high-speed rail station that connects to London St Pancras, and it sits on the River Stour near the edge of the Weald.',
'farnborough-uk':'Farnborough is a Hampshire town known for aviation, home to the Farnborough International Airshow held every two years and the FAST Museum of flight.',
'halesowen-uk':'Halesowen is a Dudley borough town in the West Midlands with the ruins of a medieval abbey, and The Leasowes park was landscaped by the poet William Shenstone.',
'craigavon-uk':'Craigavon is a County Armagh area planned in the 1960s and named after Lord Craigavon, and it brings together the older towns of Lurgan and Portadown.',
'wallasey-uk':"Wallasey is a Wirral town facing the mouth of the River Mersey, and its New Brighton seafront has Fort Perch Rock at the water's edge.",
'littlehampton-uk':'Littlehampton is a West Sussex seaside town at the mouth of the River Arun, and its East Beach Cafe is a well-known modern building designed by Thomas Heatherwick.',
'morley-uk':'Morley is a town in the City of Leeds with a handsome Victorian town hall, and it was the birthplace of H. H. Asquith, who became prime minister in 1908.',
'stourbridge-uk':'Stourbridge is a West Midlands town long known for glassmaking, with the Red House Glass Cone at nearby Wordsley, and its Stourbridge Town branch line is one of the shortest in Britain.',
'sittingbourne-uk':'Sittingbourne is a Kent town on Milton Creek with a long papermaking history, and the Sittingbourne and Kemsley Light Railway runs steam trains on a former paper mill line.',
'smethwick-uk':"Smethwick is a Sandwell town on the Birmingham Canal, where Thomas Telford's Galton Bridge of 1829 carries a road high above a deep cutting.",
'brentwood-uk':"Brentwood is an Essex town on the edge of London's commuter belt, with Weald Country Park and Thorndon Country Park close by for walks.",
'dunstable-uk':'Dunstable is a Bedfordshire town beneath Dunstable Downs, among the highest points of the Chiltern Hills, which are popular for kite flying and gliding.',
'welwyn-garden-city-uk':'Welwyn Garden City is a Hertfordshire town founded in 1920 on the garden city ideas of Ebenezer Howard, with tree-lined streets and planned neighbourhoods.',
'clacton-on-sea-uk':'Clacton-on-Sea is an Essex seaside resort founded in the 1870s, with a long sandy beach and a pier that has been a family favourite for generations.',
'ramsgate-uk':'Ramsgate is a Kent seaside town with the only Royal Harbour in Britain, a title granted by George IV, and the architect Augustus Pugin built his own house, The Grange, there.',
'worksop-uk':'Worksop is a Nottinghamshire market town at the heart of the area known as the Dukeries, with a medieval priory church and Clumber Park nearby.',
'pontefract-uk':'Pontefract is a West Yorkshire town with a ruined castle where Richard II died, and it is the home of the liquorice sweets known as Pontefract cakes.',
'castleford-uk':'Castleford is a West Yorkshire town where the Rivers Aire and Calder meet, on the site of a Roman fort, and it was the birthplace of the sculptor Henry Moore.',
'leighton-buzzard-uk':'Leighton Buzzard is a Bedfordshire market town on the Grand Union Canal, with a narrow gauge railway that began as a sand quarry line and now carries visitors.',
'bishops-stortford-uk':"Bishop's Stortford is a Hertfordshire market town on the River Stort, the birthplace of Cecil Rhodes, and it sits close to London Stansted Airport.",
'wallsend-uk':"Wallsend is a North Tyneside town named for the end of Hadrian's Wall, and Segedunum Roman Fort and Museum there lets visitors see the wall's eastern end.",
'redruth-uk':'Redruth is a Cornish town at the centre of the old tin and copper mining district, and the Carn Brea hill above it carries a monument and a small castle.',
'whitley-bay-uk':"Whitley Bay is a North Tyneside seaside town with the Spanish City dome on the seafront and St Mary's Lighthouse just up the coast on its tidal island.",
})
NOTES.update({
'braintree-uk':'Braintree is an Essex market town with a long textile history, from medieval wool to the Courtauld silk mills, and Braintree Museum and the Warner Textile Archive tell that story.',
'wellingborough-uk':'Wellingborough is a Northamptonshire town on the River Nene, long associated with boot and shoe making, with the Swanspool Gardens close to the centre.',
'hinckley-uk':'Hinckley is a Leicestershire town with a long hosiery and knitwear tradition, and the Bosworth Battlefield Heritage Centre, near the site of the 1485 battle, is a short drive away.',
'andover-uk':'Andover is a Hampshire town on the River Anton, home to the Museum of the Iron Age, with the Danebury hillfort a short way to the south-west.',
'fareham-uk':'Fareham is a Hampshire town at the north-west end of Portsmouth Harbour, and nearby Portchester Castle is a Roman fort with a medieval castle built inside it.',
'wokingham-uk':'Wokingham is a Berkshire market town with its Market Place at the centre, and Dinton Pastures Country Park, with its lakes and birdwatching, lies just outside it.',
'hatfield-uk':'Hatfield is a Hertfordshire town best known for Hatfield House, the Jacobean home where the young Elizabeth I spent part of her childhood, and for the University of Hertfordshire.',
'lytham-st-annes-uk':'Lytham St Annes is a Lancashire seaside resort on the Fylde coast with a pier, a restored windmill at Lytham Green, and the Royal Lytham and St Annes golf course, a regular Open Championship venue.',
'waterlooville-uk':'Waterlooville is a Hampshire town on the edge of the South Downs, and it takes its name from a local inn named after the Battle of Waterloo.',
'redcar-uk':'Redcar is a seaside town on the Tees coast in North Yorkshire, where the Zetland Lifeboat Museum keeps the Zetland, the oldest surviving lifeboat in the world.',
'newton-abbot-uk':'Newton Abbot is a Devon market town at the head of the Teign estuary, with a racecourse and Bradley Manor, a medieval house in the care of the National Trust.',
'tonbridge-uk':'Tonbridge is a Kent town on the River Medway, with a Norman castle gatehouse beside the river and a long-established school founded in 1553.',
'hitchin-uk':"Hitchin is a Hertfordshire market town with a large medieval parish church, St Mary's, and a historic market place at its centre.",
'bridlington-uk':"Bridlington is an East Yorkshire seaside town with a working harbour and a medieval priory church, and Flamborough Head's chalk cliffs and lighthouse are a short drive along the coast.",
'bicester-uk':'Bicester is an Oxfordshire town with the Bicester Village shopping outlet and Bicester Heritage, a former RAF airfield now home to classic motoring and aviation workshops.',
'haywards-heath-uk':"Haywards Heath is a West Sussex town that grew with the arrival of the railway in the 1840s, with Borde Hill Garden and Kew's Wakehurst garden both nearby.",
'newbury-uk':'Newbury is a Berkshire market town on the Kennet and Avon Canal, with a well-known racecourse, and it was the site of two Civil War battles in 1643 and 1644.',
'chorley-uk':'Chorley is a Lancashire town famous for the Chorley cake, a flat currant pastry, and Astley Hall, a historic house set in Astley Park, is close to the centre.',
'accrington-uk':'Accrington is a Lancashire town known for Accrington Stanley Football Club and for its hard NORI bricks, which were used in the foundations of the Empire State Building.',
'letchworth-garden-city-uk':"Letchworth Garden City is a Hertfordshire town founded in 1903 as the world's first garden city, planned by Ebenezer Howard's followers with open green spaces built into its layout.",
'bromsgrove-uk':'Bromsgrove is a Worcestershire market town beside the Lickey Hills Country Park, and the Avoncroft Museum of Historic Buildings there rebuilds and displays old buildings from across the Midlands.',
'exmouth-uk':'Exmouth is a Devon seaside town where the River Exe meets the sea, and its beach marks the western start of the Jurassic Coast World Heritage Site.',
'great-malvern-uk':'Great Malvern is a Worcestershire spa town at the foot of the Malvern Hills, with a medieval priory church, and the composer Edward Elgar lived and worked in the area.',
'farnham-uk':'Farnham is a Surrey market town with a Georgian town centre and Farnham Castle, once the residence of the Bishops of Winchester, standing above it.',
'canvey-island-uk':'Canvey Island is an Essex island in the Thames estuary, reached by a causeway, where the Dutch Cottage Museum is a small octagonal house built in the 1620s by Dutch workers who drained the marshes.',
'pontypool-uk':'Pontypool is a Torfaen town once known for japanware, a lacquered metalware, and Pontypool Park, with its Shell Grotto, sits at the edge of the town.',
'ebbw-vale-uk':'Ebbw Vale is a Blaenau Gwent town in the south Wales valleys with a long iron and steel history, hosted the Garden Festival of Wales in 1992, and was the home seat of the politician Aneurin Bevan.',
'portadown-uk':'Portadown is a County Armagh town on the River Bann and part of the Craigavon area, close to the Oxford Island nature reserve on the shore of Lough Neagh.',
'darwen-uk':"Darwen is a Lancashire town on the edge of the West Pennine Moors, topped by Darwen Tower, a landmark built in 1898 to mark the town's victory in a right-of-way dispute over the moor.",
'newtownabbey-uk':'Newtownabbey is a County Antrim borough just north of Belfast, where Mossley Mill, once a large linen mill, now houses council offices and Ulster University has a campus at Jordanstown.',
})
NOTES.update({
'grays-uk':'Grays is an Essex town on the Thames estuary and the main town of Thurrock, with Thurrock Museum in the centre and the historic Tilbury Fort a short drive away.',
'sale-uk':'Sale is a Greater Manchester town in Trafford beside the River Mersey, with the Bridgewater Canal running through it and Sale Water Park on its edge.',
'bootle-uk':'Bootle is a Merseyside town in the borough of Sefton, next to the Liverpool docks on the north side of the Mersey.',
'staines-uk':'Staines-upon-Thames is a Surrey town on the River Thames, a few miles from Runnymede, where Magna Carta was sealed in 1215.',
'redhill-uk':'Redhill is a Surrey town that grew after the railway junction opened in the 1840s, and it sits beside Reigate with the North Downs close by.',
'long-eaton-uk':'Long Eaton is a Derbyshire town beside the River Erewash that was long known for lace making.',
'havant-uk':'Havant is a Hampshire town near Portsmouth, close to Langstone Harbour, with Staunton Country Park on its northern edge.',
'leigh-uk':'Leigh is a Greater Manchester town in the Wigan borough, with the Leeds and Liverpool Canal nearby and Leigh Spinners Mill, a restored cotton mill, in the town.',
'leatherhead-uk':'Leatherhead is a Surrey town on the River Mole, with a theatre in the centre and the National Trust house of Polesden Lacey a few miles away.',
'ilkeston-uk':'Ilkeston is a Derbyshire town on the Nottinghamshire border, home to the Erewash Museum and a long-running Charter Fair each autumn.',
'prescot-uk':'Prescot is a Merseyside town with a watchmaking past, and it is home to Shakespeare North Playhouse, which opened in 2022.',
'batley-uk':'Batley is a West Yorkshire town once known for recycled wool cloth, and the Bagshaw Museum in Wilton Park sits on its edge.',
'skelmersdale-uk':'Skelmersdale is a Lancashire town designated as a new town in 1961 to take people from Merseyside.',
'fleet-uk':'Fleet is a Hampshire town with Fleet Pond, a nature reserve and the largest freshwater lake in the county.',
'coalville-uk':'Coalville is a Leicestershire town that grew from the 1830s around local coal mining, which is where its name comes from.',
'leyland-uk':'Leyland is a Lancashire town long associated with Leyland Motors, and the British Commercial Vehicle Museum tells that history.',
'rushden-uk':'Rushden is a Northamptonshire town with a long boot and shoe making history, and the Rushden Lakes shopping and leisure site sits beside it.',
'blyth-uk':'Blyth is a Northumberland port town on the North Sea coast with a long history of shipping coal.',
'chester-le-street-uk':'Chester-le-Street is a County Durham town beside the River Wear, home to the Riverside cricket ground of Durham County Cricket Club, with Lumley Castle nearby.',
'houghton-le-spring-uk':'Houghton-le-Spring is a Tyne and Wear town near Sunderland, with a medieval parish church and the annual Houghton Feast each October.',
'west-bridgford-uk':'West Bridgford is a Nottinghamshire town on the south bank of the River Trent, home to Trent Bridge cricket ground and the City Ground football stadium.',
'sutton-in-ashfield-uk':'Sutton in Ashfield is a Nottinghamshire town with a former coal and textile past, with Kings Mill Reservoir on its edge.',
'billericay-uk':'Billericay is an Essex market town on a long High Street, and it was the home of Christopher Martin, a passenger on the Mayflower in 1620.',
'borehamwood-uk':'Borehamwood is a Hertfordshire town known as a home of British film and television, with the Elstree Studios in the town.',
'hyde-uk':'Hyde is a Greater Manchester town in Tameside on the River Tame, with Werneth Low Country Park on the hill above.',
'billingham-uk':'Billingham is a Teesside town with a chemical industry past, and it hosts the Billingham International Folklore Festival.',
'hoddesdon-uk':'Hoddesdon is a Hertfordshire town in the Lee Valley, with the Rye House Gatehouse nearby, linked to the 1683 Rye House Plot.',
'swadlincote-uk':'Swadlincote is a South Derbyshire town with a clay and pottery heritage, and Sharpe\'s Pottery Museum tells that story.',
'cheshunt-uk':'Cheshunt is a Hertfordshire town on the edge of the Lee Valley Park, close to the site of the Tudor Theobalds Palace.',
'esher-uk':'Esher is a Surrey town with the National Trust garden at Claremont and the Sandown Park racecourse nearby.',
})
NOTES.update({
'bletchley-uk':'Bletchley is a Milton Keynes district best known for Bletchley Park, the Second World War codebreaking centre that is now a museum.',
'willenhall-uk':'Willenhall is a West Midlands town in the borough of Walsall, long known as a centre of the British lock-making trade, with the Willenhall Lock Museum telling that history.',
'tipton-uk':'Tipton is a Black Country town in Sandwell crossed by the Birmingham Canal Navigations, with the Black Country Living Museum a short distance away in Dudley.',
'kirkby-uk':'Kirkby is a Merseyside town in the borough of Knowsley that grew quickly from the 1950s as a planned home for families moving out of Liverpool.',
'great-sankey-uk':'Great Sankey is a town on the western side of Warrington in Cheshire, beside the Sankey Valley, where the Sankey Canal opened in the 1750s and is often described as the first canal of the Industrial Revolution.',
'stretford-uk':'Stretford is a Greater Manchester town in Trafford and the home of Old Trafford, both the football stadium and the county cricket ground.',
'eccles-uk':'Eccles is a Greater Manchester town in Salford that gave its name to the Eccles cake, a flaky pastry filled with currants.',
'wigston-magna-uk':'Wigston Magna is a Leicestershire town where hosiery was once made on hand frames, and the Framework Knitters Museum in Wigston keeps that trade alive.',
'totton-uk':'Totton is a Hampshire town at the head of Southampton Water on the edge of the New Forest, with the Eling Tide Mill, a working tidal mill, on its shore.',
'strood-uk':'Strood is a Kent town on the west bank of the River Medway, facing Rochester and its Norman castle across the water.',
'cramlington-uk':'Cramlington is a Northumberland town that was developed as a new town from the 1960s, and a large specialist emergency hospital opened there in 2015.',
'brighouse-uk':'Brighouse is a West Yorkshire town in Calderdale on the Calder and Hebble Navigation, with a canal basin in the town and a long tradition of brass band music.',
'wisbech-uk':'Wisbech is a Cambridgeshire Fenland town on the River Nene, with Georgian riverside streets and Peckover House, a National Trust property with a walled garden.',
'rayleigh-uk':'Rayleigh is an Essex town with a restored windmill in the High Street and the National Trust site of Rayleigh Mount, once a Norman castle.',
'whitstable-uk':'Whitstable is a Kent coastal town famous for its oysters, with a working harbour and an annual oyster festival each summer.',
'epsom-uk':'Epsom is a Surrey town known worldwide for the Derby, run at Epsom Downs racecourse, and for Epsom salts, first found in a local spring.',
'christchurch-uk':'Christchurch is a Dorset town where the Avon and Stour rivers meet the sea, with the Norman Christchurch Priory and Mudeford Quay close by.',
'thornton-cleveleys-uk':'Thornton-Cleveleys is a Lancashire town on the Fylde coast north of Blackpool, with Marsh Mill, a restored windmill, and a long promenade by the sea.',
'aberdare-uk':'Aberdare is a Welsh town at the head of the Cynon Valley in Rhondda Cynon Taf, grown on coal and iron, with Aberdare Park in the centre.',
'bedworth-uk':'Bedworth is a Warwickshire town between Coventry and Nuneaton with a coal mining past, and it is part of the borough of Nuneaton and Bedworth.',
'rutherglen-uk':'Rutherglen is a South Lanarkshire town just southeast of Glasgow on the River Clyde, and one of the oldest royal burghs in Scotland, dating to the 12th century.',
'deal-uk':'Deal is a Kent seaside town with a Tudor castle built by Henry VIII, a pier, and a long shingle seafront facing the Downs.',
'saint-neots-uk':'Saint Neots is a Cambridgeshire market town on the River Great Ouse, with riverside parks and a long market square at its centre.',
'cambuslang-uk':'Cambuslang is a South Lanarkshire town on the River Clyde just east of Glasgow, remembered for the Cambuslang Revival, a religious gathering of thousands in 1742.',
'harpenden-uk':'Harpenden is a Hertfordshire town with a large open common and Rothamsted Research, one of the oldest agricultural research stations in the world.',
'burgess-hill-uk':'Burgess Hill is a West Sussex town that grew after the railway on the London to Brighton line opened in the 1840s.',
'spalding-uk':'Spalding is a Lincolnshire Fenland town on the River Welland, long known for bulb growing and its spring flower parade, with Ayscoughfee Hall and its gardens in the centre.',
'winsford-uk':'Winsford is a Cheshire town on the River Weaver with a long salt-making history, and rock salt is still mined beneath the town.',
'camberley-uk':'Camberley is a Surrey town beside Sandhurst, home of the Royal Military Academy, with the Surrey Heath Museum and Frimley Lodge Park nearby.',
'wishaw-uk':'Wishaw is a North Lanarkshire town next to Motherwell with a coal and steel past, and Wishaw General Hospital serves the surrounding area.',
})
NOTES.update({
'buckley-uk':'Buckley is a Flintshire town in north-east Wales that was long known for pottery and brick making from local clay.',
'tonypandy-uk':"Tonypandy is a town in the Rhondda Valley in Rhondda Cynon Taf, remembered for the Tonypandy riots of 1910 during a miners' dispute.",
'ellesmere-port-town-uk':"Ellesmere Port is a Cheshire town on the Manchester Ship Canal, where the National Waterways Museum tells the story of Britain's canals, and Cheshire Oaks outlet village sits beside the M53.",
'bebington-uk':'Bebington is a Wirral town in Merseyside that includes Port Sunlight, the model village built by William Lever for the workers of his soap factory.',
'huyton-uk':'Huyton is a Merseyside town in the borough of Knowsley, on the eastern edge of Liverpool, and it was the constituency of the former prime minister Harold Wilson.',
'urmston-uk':'Urmston is a Greater Manchester town in Trafford, beside the Manchester Ship Canal and close to Trafford Park.',
'middleton-uk':'Middleton is a Greater Manchester town in the borough of Rochdale, north of Manchester, with a past in cotton and silk weaving.',
'tynemouth-uk':'Tynemouth is a North Tyneside seaside town at the mouth of the River Tyne, with the ruins of a priory and castle on the headland and a wide beach at Longsands.',
'north-shields-uk':'North Shields is a North Tyneside town on the River Tyne, known for its Fish Quay and for the Shields Ferry that crosses the river to South Shields.',
'banstead-uk':'Banstead is a Surrey town on the southern edge of London, on the edge of Banstead Downs, in the borough of Reigate and Banstead.',
'south-benfleet-uk':'South Benfleet is an Essex town in Castle Point, close to Canvey Island and the ruins of Hadleigh Castle.',
'chadderton-uk':'Chadderton is a Greater Manchester town in Oldham borough on the Rochdale Canal, with a cotton-mill past.',
'tyldesley-uk':'Tyldesley is a Greater Manchester town in the borough of Wigan that grew on cotton spinning and coal mining, with an 18th-century Georgian church known as Tyldesley Top Chapel.',
'walkden-uk':'Walkden is a Greater Manchester town in Salford next to Worsley and the Bridgewater Canal, with a coal mining past.',
'bloxwich-uk':'Bloxwich is a West Midlands town in the borough of Walsall, historically known for small metal trades such as awl-blade making.',
'wednesfield-uk':'Wednesfield is a West Midlands town in Wolverhampton on the Wyrley and Essington Canal, with a history in lock and tool making.',
'prestwich-uk':'Prestwich is a Greater Manchester town in the borough of Bury, beside Heaton Park, one of the largest municipal parks in Europe.',
'arnold-uk':'Arnold is a Nottinghamshire town just north-east of Nottingham in the borough of Gedling, long associated with the hosiery trade.',
'yeadon-uk':'Yeadon is a West Yorkshire town in the city of Leeds, and Leeds Bradford Airport is on the hill above it.',
'loughton-uk':'Loughton is an Essex town on the edge of Epping Forest, within easy reach of London by the Central line.',
'newburn-uk':'Newburn is a town on the River Tyne on the west side of Newcastle, where a Scottish army won the Battle of Newburn Ford in 1640.',
'felling-uk':'Felling is a Gateshead town on the south side of the Tyne, remembered for the Felling colliery disaster of 1812, one of the early mining tragedies in the north-east.',
'briton-ferry-uk':'Briton Ferry is a Neath Port Talbot town at the mouth of the River Neath on Swansea Bay, with a long history of docks and steelmaking.',
'coity-uk':'Coity is a Bridgend town in South Wales, built around Coity Castle, a medieval castle ruin.',
'kingswood-uk':'Kingswood is a South Gloucestershire town on the eastern edge of Bristol, a coal-mining area where John Wesley preached to the colliers in the 1730s.',
'mangotsfield-uk':'Mangotsfield is a South Gloucestershire town on the north-east edge of Bristol, once a railway junction whose old line is now the Bristol and Bath Railway Path.',
'ewell-uk':'Ewell is a Surrey town in the borough of Epsom and Ewell, with Bourne Hall Museum and Nonsuch Park close by.',
'stanley-uk':'Stanley is a County Durham town with a coal mining past, a few miles from Beamish, the open-air museum of life in the north-east.',
'deeside-uk':'Deeside is an area of Flintshire in north-east Wales on the River Dee estuary, known for its large industrial park and the nearby Airbus wing factory at Broughton.',
'aston-uk':'Aston is a Birmingham district with Aston Hall, a Jacobean mansion, and Villa Park, the home of Aston Villa football club.',
'lower-earley-uk':'Lower Earley is a Reading suburb built mostly from the late 1970s as one of the largest new housing developments in the area.',
})
def slugify(n):
    n=unicodedata.normalize('NFKD',n).encode('ascii','ignore').decode().lower()
    return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',n)).strip('-')
gc=geonamescache.GeonamesCache()
cities=[c for c in gc.get_cities().values() if c['countrycode']==CC and c['admin1code'] in cfg['regions'] and c['name'] not in BLOCK and c['population']>=30000]
cities.sort(key=lambda c:-c['population'])
seen={}
for c in cities:
    rn,ra=cfg['regions'][c['admin1code']]
    c['region'],c['ra']=rn,ra
    c['slug']='%s-uk'%slugify(c['name'])
cities=[c for i,c in enumerate(cities) if c['slug'] not in {d['slug'] for d in cities[:i]}]
cities=[c for c in cities if c['slug'] in NOTES or os.path.exists('ai-classes/'+c['slug'])]  # only towns with hand-written local notes (or already built); smaller towns only when hand-written local notes exist
tpl=open('ai-classes/beaumont-tx/index.html').read()
head_style=re.search(r'<link rel="icon".*?</head>',tpl,re.S).group(0)  # icons, fonts, style
head_style=re.sub(r'<script type="application/ld\+json">.*?</script>','',head_style,flags=re.S)  # drop the template city's own JSON-LD so each page only carries its own
foot=tpl[tpl.index('</main>'):]
def hav(a,b):
    p=math.pi/180; dl=(b['longitude']-a['longitude'])*p; x=math.sin((b['latitude']-a['latitude'])*p/2)**2+math.cos(a['latitude']*p)*math.cos(b['latitude']*p)*math.sin(dl/2)**2
    return 12742*math.asin(math.sqrt(x))
ref=datetime.datetime(2027,1,12,19,0,tzinfo=ZoneInfo('America/New_York'))  # a Tuesday, standard time
def local_times(tz):
    z=ZoneInfo(tz); rows=[]
    for day,h,m,off in (('Saturday',10,0,4),('Tuesday',19,0,0),('Thursday',19,0,2)):
        d=(ref+datetime.timedelta(days=off)).replace(hour=h,minute=m).astimezone(z)
        t=d.strftime('%-I:%M %p').replace(':00','').lower()
        t={'12 am':'midnight','12 pm':'midday'}.get(t,t)
        shifted=d.strftime('%A')!=(ref+datetime.timedelta(days=off)).strftime('%A')
        rows.append((day,t,d.strftime('%A') if shifted else ''))
    return rows
def tzname(tz):
    return 'UK time'
LIB={'london-uk':'your local London borough library','birmingham-uk':'the Library of Birmingham and its branch libraries','glasgow-uk':'Glasgow Libraries','manchester-uk':'Manchester Libraries','sheffield-uk':'Sheffield Libraries','leeds-uk':'Leeds Libraries','edinburgh-uk':'Edinburgh Libraries','liverpool-uk':'Liverpool Libraries','bristol-uk':'Bristol Libraries','cardiff-uk':'Cardiff Libraries','leicester-uk':'Leicester Libraries','belfast-uk':'Libraries NI','newcastle-upon-tyne-uk':'Newcastle City Library','nottingham-uk':'Nottingham City Libraries','aberdeen-uk':'Aberdeen City Libraries','dundee-uk':'Leisure and Culture Dundee libraries','swansea-uk':'Swansea Libraries','coventry-uk':'Coventry Libraries','bradford-uk':'Bradford Libraries','southampton-uk':'Southampton City Libraries','plymouth-uk':'Plymouth Libraries','brighton-uk':'Brighton and Hove Libraries','oxford-uk':'Oxfordshire County Libraries','cambridge-uk':'Cambridgeshire Libraries','york-uk':'York Explore libraries'}
POOL=['Explain in plain words how to book a GP appointment and use {health}, and what I should have ready before I ring.','I am choosing between two broadband and mobile deals in {n}. Ask me about my usage, then compare them in a simple table.','Help me write a polite email to my landlord or housing association in {n} about a repair that has not been done.','I got a text that looks like it is from {reg}. I will paste it with my details removed. Is it likely a scam?','Plan a relaxed day out from {n} by train or bus for someone who does not like long journeys. Ask me my interests first.','Help me make a monthly budget. I will describe my pension, bills and spending and you ask what is missing.','Explain the difference between the State Pension and a private pension in simple terms, and tell me what to double-check with the official service.','Write a friendly note inviting my neighbours in {n} to a small get-together.','Help me prepare questions for my next GP or hospital appointment about a medication I take.','Teach me, one small step at a time, how to video call my family from my phone.']
import hashlib
def ranks(c,cities):
    reg=[x for x in cities if x['region']==c['region'] and x['population']>=50000]; reg.sort(key=lambda x:-x['population'])
    return reg.index(c)+1,len(reg)
today=datetime.date.today().isoformat(); sm=open('sitemap.xml').read(); smadd=''; made=0
os.makedirs('ai-classes/'+cfg['slug'],exist_ok=True)
GUIDES=[('is-ai-safe-to-use','Is AI Safe to Use?'),('what-is-chatgpt','What Is ChatGPT?'),('how-to-spot-an-ai-scam-text','How to Spot an AI Scam Text'),('free-ai-classes-for-beginners-online','Free AI Classes for Beginners Online: 6 Ways to Start Today'),('what-to-expect-in-your-first-live-ai-class','What to Expect in Your First Live AI Class')]
for c in cities:
    if made>=LIMIT: break
    d=c['slug']
    if os.path.exists('ai-classes/'+d) and not FORCE: continue
    n,r,pop,tz=c['name'],c['region'],c['population'],c['timezone']
    near=sorted((x for x in cities if x is not c),key=lambda x:hav(c,x))[:6]
    ptxt='about {:,}'.format(round(pop,-3))
    rows=local_times(tz); tn=tzname(tz)
    trs=''.join('<tr><td>%s</td><td>%s%s</td></tr>'%(day+(' (best fit for the UK)' if day=='Saturday' else ' evening (US time)'),t,(' (early %s)'%nd if nd else '')) for day,t,nd in rows)
    title='Free AI Classes for Adults in %s, %s (Online)'%(n,r)
    desc="Free live AI class for adults in %s, %s. Online on Zoom, small groups, no experience needed. Class times shown in your local time."%(n,r)
    url='https://riside.com/ai-classes/%s/'%d
    faq=[('Are the classes in person in %s?'%n,'No. Classes are live on Zoom, so you join from home in %s on a phone, tablet or computer. Groups are small so you can ask questions out loud.'%n),
         ('What does it cost?','Your first class is free. After that, membership is %s, locked in for as long as you stay.'%cfg['price']),
         ('What time are classes in %s?'%n,'The Saturday class suits the UK best: it runs at %s UK time. The Tuesday and Thursday classes are in the US evening, which falls at %s in the UK, so most people in %s join on Saturday. Times convert automatically to your device on the sign-up form.'%(rows[0][1],rows[1][1],n)),
         ('Do I need experience?','No. If you can open a web page, you can start. Our first six weeks are made for beginners.')]
    ld=[{"@context":"https://schema.org","@type":"Course","name":"Everyday AI for Adults (live online, for learners in %s, %s)"%(n,r),"description":"A free first class, then a weekly live beginner class on ChatGPT, Claude and Gemini. Taught on Zoom in groups of 12 or fewer.","provider":{"@id":"https://riside.com/#org"},"educationalLevel":"Beginner","inLanguage":"en","offers":{"@type":"Offer","category":"Free first class, then a monthly membership","price":"0","priceCurrency":"USD","url":"https://riside.com/#reserve","availability":"https://schema.org/InStock"},"hasCourseInstance":{"@type":"CourseInstance","courseMode":"online","courseWorkload":"PT1H","instructor":{"@type":"Person","name":"Holden Eckard"}}},
        {"@context":"https://schema.org","@type":"WebPage","name":"AI Classes for Adults in %s, %s"%(n,r),"description":desc,"url":url,"inLanguage":"en","publisher":{"@id":"https://riside.com/#org"}},
        {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]},
        {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://riside.com/"},{"@type":"ListItem","position":2,"name":"Classes by city","item":"https://riside.com/ai-classes/"},{"@type":"ListItem","position":3,"name":cfg['name'],"item":"https://riside.com/ai-classes/%s/"%cfg['slug']},{"@type":"ListItem","position":4,"name":"%s, %s"%(n,r),"item":url}]}]
    import json
    li=''.join('<li><a href="/ai-classes/%s/">%s, %s</a> <small>(%d mile%s)</small></li>'%(x['slug'],e(x['name']),e(x['region']),round(hav(c,x)*0.621),'' if round(hav(c,x)*0.621)==1 else 's') for x in near)
    sc=''.join('<li><b>%s</b> %s</li>'%s for s in cfg['scams'])
    hp=''.join('<li><b>%s</b> %s</li>'%(a,b.format(c=e(n))) for a,b in cfg['help'])
    fq=''.join('<details><summary>%s</summary><p>%s</p></details>'%(e(q),e(a)) for q,a in faq)
    pv=NATION[c['ra']]; rk,nreg=ranks(c,cities) if pop>=50000 else (0,0)
    bigger=[x for x in cities if x['population']>pop*1.5 and x['region']==c['region'] and x is not c]
    big=min(bigger,key=lambda x:hav(c,x)) if bigger else None
    gl=[]
    if pop>=50000 and d not in NOTES: gl.append(('%s is the largest of the %d places in %s with 50,000 or more people.'%(e(n),nreg,e(r)) if rk==1 else '%s is number %d of the %d places in %s with 50,000 or more people, ranked by size.'%(e(n),rk,nreg,e(r))))
    if big and hav(c,big)<400: gl.append('The nearest larger place in %s is <a href="/ai-classes/%s/">%s</a>, about %d mile%s away.'%(e(r),big['slug'],e(big['name']),round(hav(c,big)*0.621),'' if round(hav(c,big)*0.621)==1 else 's'))
    elif rk>1: gl.append('Its nearest cities of similar size are listed at the bottom of this page.')
    if d in NOTES: gl.insert(0,NOTES[d])
    gl.append('Class times convert to your local time (%s) so you never have to do the math.'%tn)
    lib=LIB.get(d)
    gl.append(('Free computer help is available at %s and other branches.'%lib) if lib else 'Ask your local public library branch about free computer help and Wi-Fi.')
    glance='<h2>%s at a glance</h2><ul class="loc">%s</ul>'%(e(n),''.join('<li>%s</li>'%g for g in gl))
    k=int(hashlib.md5(d.encode()).hexdigest(),16)
    pool=[POOL[(k+i*3)%len(POOL)] for i in range(3)]
    pool=list(dict.fromkeys(pool))
    while len(pool)<3: pool.append(POOL[(k+len(pool)*7+1)%len(POOL)]); pool=list(dict.fromkeys(pool))
    pr=''.join('<div class="prompt"><small>Copy and paste</small><p>%s</p></div>'%e(q.format(n=n,r=r,reg=pv['reg'],health=pv['health'])) for q in pool)
    sc2=[cfg['scams'][(k+i*2)%len(cfg['scams'])] for i in range(3)]
    sc2=list(dict.fromkeys(sc2))
    sc2+= [x for x in cfg['scams'] if x not in sc2][:3-len(sc2)]
    sc2=sc2+[('Fake official messages.','Watch for %s. Do not click links in unexpected messages. Go to the official website by typing its address yourself.'%pv['txt'])]
    sc=''.join('<li><b>%s</b> %s</li>'%s for s in sc2)
    hp2=[(a,b) for a,b in cfg['help'] if not a.startswith('Public library')]
    hp2.insert(0,('Public library.',('Free computer help, classes and Wi-Fi are available at %s. '%lib if lib else 'Most public libraries near %s offer free computer help, classes and Wi-Fi. '%n)+'Ask at the front desk what is offered.'))
    hp2.insert(1,(pv['age'][2]+'.','%s offers free advice for older people on %s, and local branches often run IT help sessions near {c}.'%(pv['age'][0],pv['age'][1])))
    hp2.insert(2,('Advice on consumer problems.',CONS[c['ra']]))
    hp2.insert(3,('Where to report fraud.',FRAUD[c['ra']]))
    hp2.append(('Reporting and official services.','%s For health services see %s, for driving and vehicle services see %s, and for consumer problems contact %s.'%(pv['police'],pv['health'],pv['reg'],pv['cons'])))
    hp=''.join('<li><b>%s</b> %s</li>'%(a,b.format(c=e(n))) for a,b in hp2)
    page=('<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n<title>%s | Riside</title>\n<meta name="description" content="%s">\n<link rel="canonical" href="%s"><meta name="robots" content="index,follow,max-image-preview:large">\n<meta property="og:type" content="website"><meta property="og:site_name" content="Riside Academy"><meta property="og:title" content="%s | Riside"><meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:image" content="https://riside.com/images/og-image.jpg?v=2">\n<meta name="twitter:card" content="summary_large_image">\n'%(e(title),e(desc),url,e(title),e(desc),url)
      +head_style[:head_style.index('</head>')].replace('\n','',0).split('\n',0)[0]
      +'<script type="application/ld+json">%s</script></head>'%json.dumps(ld)
      +'<body><div class="wrap"><header><a class="logo" href="/" aria-label="Riside Academy">riside<i class="sun"></i></a><nav><a href="/guides/">Guides</a><a href="/?src=city-hub#reserve">Free class</a></nav></header><main>'
      +'<p class="crumb"><a href="/">Home</a> / <a href="/ai-classes/">Classes by city</a> / <a href="/ai-classes/%s/">%s</a> / %s, %s</p>'%(cfg['slug'],cfg['name'],e(n),e(r))
      +'<article><h1>AI Classes Near Me in %s, %s: Free Live Online Class for Adults</h1>'%(e(n),e(r))
      +'<p class="lede">%s is home to %s people in %s, %s. If you live there, you can join a small live class that teaches everyday AI in plain words. Your first class is free and everything happens on Zoom from home.</p>'%(e(n),ptxt,e(r),cfg['name'])
      +'<div class="cta"><h2>Reserve a free seat</h2><p>One hour, small group, no experience needed.</p><a class="btn" href="/?src=city-%s#reserve">Join the free class</a></div>'%d
      +'<p>Looking for AI classes near you? Riside is live and online, so there is nothing to travel to in %s. Join the free first class from home, ask questions out loud, and leave with something you can use the same day. See <a href="/guides/free-ai-classes-for-beginners-online/">free ways to start learning AI</a> or <a href="/guides/what-to-expect-in-your-first-live-ai-class/">what happens in your first class</a>.</p>'%e(n)
      +glance+'<h2>Class times in %s</h2><table><tr><th>Day</th><th>Your time (%s)</th></tr>%s</table><p class="fine">Shown in %s time. Prices are in US dollars: %s. Groups hold 12 people, so every question gets answered.</p>'%(e(n),tn,trs,'UK',e(cfg['price']))
      +'<h2>What you will learn</h2><p>You will learn to use tools like ChatGPT, Claude and Gemini for real life: understanding a confusing letter, planning a trip, checking whether a message is a scam, and writing a note you are proud of. The best way to learn is to try things on questions from your own day.</p>'
      +'<h2>Try these questions today</h2><p>Paste any of these into ChatGPT, Claude or Gemini:</p>'+pr
      +'<h2>Scams to watch for in %s</h2><ul class="loc">%s</ul>'%(e(n),sc)
      +'<h2>Free help for %s residents</h2><ul class="loc">%s</ul>'%(e(n),hp)
      +'<div class="tip"><b>Good to know.</b> Riside Academy is online, so you do not need to travel anywhere. A phone, tablet or laptop with a camera and internet is all it takes.</div>'
      +'<h2>Common questions</h2>%s'%fq
      +'<div class="cta"><h2>Ready to try it?</h2><p>Join a free live class on Zoom from %s. No sign-up fee.</p><a class="btn" href="/?src=city-%s#reserve">Reserve a free seat</a></div>'%(e(n),d)
      +'<h2>Nearby cities</h2><p class="fine">Browse <a href="/ai-classes/%s/">every %s city page</a>.</p><ul class="related">%s</ul>'%(cfg['slug'],cfg['name'],li)
      +'<h2>More guides</h2><ul class="related">%s</ul></article>'%''.join('<li><a href="/guides/%s/">%s</a></li>'%g for g in GUIDES)
      +foot)
    os.makedirs('ai-classes/'+d,exist_ok=True); open('ai-classes/%s/index.html'%d,'w').write(page); made+=1
    if url not in sm: smadd+='  <url><loc>%s</loc><lastmod>%s</lastmod><changefreq>monthly</changefreq><priority>0.5</priority></url>\n'%(url,today)
# country hub
allc=[c for c in cities if os.path.exists('ai-classes/'+c['slug'])]
byreg={}
for c in allc: byreg.setdefault(c['region'],[]).append(c)
hub=''.join('<h2>%s</h2><ul class="related">%s</ul>'%(rg,''.join('<li><a href="/ai-classes/%s/">%s</a></li>'%(c['slug'],e(c['name'])) for c in sorted(l,key=lambda c:c['name']))) for rg,l in sorted(byreg.items()))
ht='AI Classes in %s: Free Live Online Class for Adults'%cfg['name']
hurl='https://riside.com/ai-classes/%s/'%cfg['slug']
hd=('<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n<title>%s | Riside</title>\n<meta name="description" content="Free live AI classes for adults in %s. Online on Zoom, small groups, no experience needed. Find your city."><link rel="canonical" href="%s"><meta name="robots" content="index,follow">\n'%(e(ht),cfg['name'],hurl)
   +head_style[:head_style.index('</head>')]+'</head><body><div class="wrap"><header><a class="logo" href="/" aria-label="Riside Academy">riside<i class="sun"></i></a><nav><a href="/guides/">Guides</a><a href="/?src=city-hub#reserve">Free class</a></nav></header><main><p class="crumb"><a href="/">Home</a> / <a href="/ai-classes/">Classes by city</a> / %s</p><article><h1>%s</h1><p class="lede">Riside runs a free live AI class for adults on Zoom. Pick your city to see class times in your own time zone.</p>%s</article></main>'%(cfg['name'],e(ht),hub)
   +foot[foot.index('</main>')+7:])
open('ai-classes/%s/index.html'%cfg['slug'],'w').write(hd)
if hurl not in sm: smadd+='  <url><loc>%s</loc><lastmod>%s</lastmod><changefreq>weekly</changefreq><priority>0.6</priority></url>\n'%(hurl,today)
if smadd: open('sitemap.xml','w').write(sm.replace('</urlset>',smadd+'</urlset>'))
print('made',made,'total cities',len(allc))
