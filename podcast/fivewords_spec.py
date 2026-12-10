# 06:30 "5 new words" Shorts (format of the first 1K Short: challenge hook, WORD 1/5 to 5/5 wrong vs right,
# IPA, syllables, meaning, Fury scene, example, end card). Week 23 to 29 Nov 2026.
# word = (wrong, word, ipa, parts, meaning, example with *key*, scene items [(emoji, x, y, size)], pose, sign)
ROOMC = ("#FFE9F4", "#FFF7FB", "#E8D3BE")
OFFC = ("#F1E8FF", "#FBF7FF", "#E2C9A8")
KIT = ("#FFF4D6", "#FFFBEF", "#E8D3BE")
SKY = ("#E2F3FF", "#F5FBFF", "#CFD8E3")
CLIN = ("#E6FFF4", "#F6FFFB", "#CFE7DC")
FIVE = {
"f23_food": dict(chip="Food words 🍽️",
  hook="Chefs hear you say these five food words wrong. Can you get five out of five?",
  end="How many did you get right? Comment your score. Practice every English sound with real audio on our website.",
  words=[
   ("re · cipe (ree SYPE)", "recipe", "/ˈresəpi/", "3 parts: RES · uh · pee", "the steps to cook a dish", "This *recipe* is so easy.", KIT, [("📖", 460, 110, 140), ("🍳", 690, 150, 130)], "point", "Word one. Recipe. Recipe. The steps to cook a dish. This recipe is so easy."),
   ("sal · mon (L spoken)", "salmon", "/ˈsæmən/", "silent L: SAM · un", "a pink fish", "Grilled *salmon* for dinner tonight.", KIT, [("🐟", 470, 110, 150), ("🍋", 700, 170, 100)], "yay", "Word two. Salmon. Salmon. The L is silent. Grilled salmon for dinner tonight."),
   ("al · mond (AL MOND)", "almond", "/ˈɑːmənd/", "soft L: AH · mund", "a small nut", "I snack on *almonds* every day.", KIT, [("🥜", 480, 120, 140), ("🥛", 700, 140, 120)], "speak", "Word three. Almond. Almond. A small nut. I snack on almonds every day."),
   ("des · ert (like the sandy one)", "dessert", "/dɪˈzɝːt/", "stress on 2: dih · ZURT", "the sweet food after a meal", "Let's save room for *dessert*.", KIT, [("🍰", 470, 110, 150), ("🍨", 700, 150, 110)], "yay", "Word four. Dessert. Dessert. Stress the second part. Let's save room for dessert."),
   ("let · tuce (LET TOOS)", "lettuce", "/ˈletɪs/", "2 parts: LET · iss", "green leaves in a salad", "No *lettuce* on my burger, please.", KIT, [("🥬", 470, 110, 150), ("🍔", 700, 150, 120)], "warn", "Word five. Lettuce. Lettuce. Green leaves in a salad. No lettuce on my burger, please."),
  ]),
"f24_work": dict(chip="Work words 💼",
  hook="Your boss notices when you say these five work words wrong. Test yourself!",
  end="How many did you get right? Tell me in the comments. Hear every sound with IPA on our website.",
  words=[
   ("sche · du · le (3 parts)", "schedule", "/ˈskedʒuːl/", "US: SKEJ · ool", "a plan of times and dates", "Let's check the *schedule* first.", OFFC, [("📅", 470, 100, 150), ("⏰", 700, 160, 110)], "point", "Word one. Schedule. Schedule. A plan of times and dates. Let's check the schedule first."),
   ("de · ter · mine (MINE)", "determine", "/dɪˈtɝːmɪn/", "ends in MIN: dih · TUR · min", "to decide or find out", "The data will *determine* our next step.", OFFC, [("🔍", 470, 110, 140), ("📊", 700, 150, 120)], "think", "Word two. Determine. Determine. It ends like min, not mine. The data will determine our next step."),
   ("EX · e · cu · tive", "executive", "/ɪɡˈzekjətɪv/", "stress on 2: ig · ZEK · yuh · tiv", "a senior manager", "She's a sales *executive*.", OFFC, [("👩🏻‍💼", 480, 100, 150), ("🏢", 700, 120, 130)], "yay", "Word three. Executive. Executive. A senior manager. She's a sales executive."),
   ("a · na · LY · sis", "analysis", "/əˈnæləsɪs/", "stress on 2: uh · NAL · uh · sis", "a careful study of something", "I'll send the *analysis* tonight.", OFFC, [("📈", 470, 110, 140), ("💻", 700, 150, 120)], "point", "Word four. Analysis. Analysis. Stress the second part. I'll send the analysis tonight."),
   ("pur · CHASE", "purchase", "/ˈpɝːtʃəs/", "2 parts: PUR · chis", "to buy, or the thing you buy", "Please approve the *purchase* by Friday.", OFFC, [("🛒", 470, 110, 140), ("✅", 700, 150, 110)], "warn", "Word five. Purchase. Purchase. It means buy. Please approve the purchase by Friday."),
  ]),
"f25_travel": dict(chip="Travel words ✈️",
  hook="Tourists say these five words wrong all the time. Can you say them right?",
  end="How many did you get right? Comment below. Practice speaking for your next trip on our website.",
  words=[
   ("is · land (IZ land)", "island", "/ˈaɪlənd/", "silent S: EYE · lund", "land with water all around", "We took a boat to the *island*.", SKY, [("🏝️", 470, 100, 160), ("⛵", 700, 170, 110)], "yay", "Word one. Island. Island. The S is silent. We took a boat to the island."),
   ("cas · tle (KAS tel)", "castle", "/ˈkæsəl/", "silent T: KAS · ul", "a big old stone home of kings", "The *castle* opens at nine.", SKY, [("🏰", 470, 90, 170), ("👑", 710, 170, 100)], "point", "Word two. Castle. Castle. The T is silent. The castle opens at nine."),
   ("MU · seum", "museum", "/mjuˈziːəm/", "stress on 2: myoo · ZEE · um", "a place to see art or history", "Is the *museum* free on Sundays?", SKY, [("🏛️", 470, 100, 160), ("🖼️", 710, 160, 110)], "think", "Word three. Museum. Museum. Stress the middle. Is the museum free on Sundays?"),
   ("suite (like SUIT)", "suite", "/swiːt/", "sounds like SWEET", "a big hotel room with a living area", "Wow, they gave us a *suite*!", SKY, [("🛏️", 470, 120, 150), ("🛋️", 700, 160, 120)], "yay", "Word four. Suite. Suite. It sounds like sweet. Wow, they gave us a suite!"),
   ("fo · REIGN", "foreign", "/ˈfɔːrən/", "silent G: FOR · un", "from another country", "Do you accept *foreign* cards?", SKY, [("💳", 470, 120, 140), ("🌍", 700, 140, 130)], "speak", "Word five. Foreign. Foreign. The G is silent. Do you accept foreign cards?"),
  ]),
"f26_health": dict(chip="Doctor words 🩺",
  hook="Ninety percent of learners say these doctor words wrong. Are you one of them?",
  end="How many did you get right? Write your score. Train your ear with real audio on our website.",
  words=[
   ("sto · MATCH", "stomach", "/ˈstʌmək/", "CH sounds like K: STUM · uk", "where your food goes", "My *stomach* hurts a little.", CLIN, [("🤢", 480, 110, 140), ("🩺", 700, 150, 120)], "oops", "Word one. Stomach. Stomach. The C H sounds like K. My stomach hurts a little."),
   ("mus · cle (MUS kel)", "muscle", "/ˈmʌsəl/", "silent C: MUS · ul", "the body part that moves you", "I pulled a *muscle* at the gym.", CLIN, [("💪", 470, 110, 150), ("🏋️", 700, 150, 120)], "warn", "Word two. Muscle. Muscle. The C is silent. I pulled a muscle at the gym."),
   ("k · nee (KUH nee)", "knee", "/niː/", "silent K: NEE", "the middle joint of your leg", "My *knee* is a bit swollen.", CLIN, [("🦵", 480, 110, 150), ("🧊", 700, 170, 100)], "oops", "Word three. Knee. Knee. The K is silent. My knee is a bit swollen."),
   ("co · ugh (KOW)", "cough", "/kɔːf/", "GH sounds like F: KOFF", "pushing air out of your throat, loudly", "I've had a *cough* for three days.", CLIN, [("😷", 480, 110, 140), ("🍵", 700, 160, 110)], "listen", "Word four. Cough. Cough. G H sounds like F. I've had a cough for three days."),
   ("me · di · ci · ne (4 parts)", "medicine", "/ˈmedəsən/", "3 parts: MED · uh · sun", "something you take to feel better", "Take this *medicine* after meals.", CLIN, [("💊", 470, 110, 150), ("🥄", 700, 160, 110)], "point", "Word five. Medicine. Medicine. Just three parts. Take this medicine after meals."),
  ]),
"f27_money": dict(chip="Money words 💸",
  hook="Black Friday quiz! You probably say these five money words wrong. Let's check.",
  end="How many did you get right? Comment your score. Learn finance English for free on our website.",
  words=[
   ("debt (B spoken)", "debt", "/det/", "silent B: DET", "money you still have to pay back", "He finally paid off his *debt*.", OFFC, [("🧾", 470, 110, 140), ("💸", 700, 150, 120)], "oops", "Word one. Debt. Debt. The B is silent. He finally paid off his debt."),
   ("mort · gage (MORT gayj)", "mortgage", "/ˈmɔːrɡɪdʒ/", "silent T: MOR · gij", "a bank loan to buy a home", "Our *mortgage* is due on the first.", OFFC, [("🏠", 470, 100, 150), ("🏦", 700, 150, 120)], "think", "Word two. Mortgage. Mortgage. The T is silent. Our mortgage is due on the first."),
   ("sa · LA · ry", "salary", "/ˈsæləri/", "stress on 1: SAL · uh · ree", "the money you earn from your job", "The new job has a better *salary*.", OFFC, [("💰", 470, 110, 150), ("💼", 700, 150, 120)], "yay", "Word three. Salary. Salary. Stress the first part. The new job has a better salary."),
   ("GWA · ran · tee", "guarantee", "/ˌɡerənˈtiː/", "silent U, stress on 3: gair · un · TEE", "a promise that a product will work", "It comes with a two year *guarantee*.", OFFC, [("📜", 470, 110, 140), ("✅", 700, 160, 110)], "point", "Word four. Guarantee. Guarantee. The U is silent. It comes with a two year guarantee."),
   ("lu · xu · ry (LUKS oo ree)", "luxury", "/ˈlʌkʃəri/", "X sounds like KSH: LUK · shuh · ree", "very expensive and comfortable", "A *luxury* watch? Not this month!", OFFC, [("💎", 470, 110, 140), ("⌚", 700, 150, 120)], "warn", "Word five. Luxury. Luxury. A luxury watch? Not this month!"),
  ]),
"f28_home": dict(chip="Home words 🏠",
  hook="Can you say cupboard? Five home words almost everyone gets wrong. Try it!",
  end="How many did you get right? Comment below. Practice the hard sounds with real audio on our website.",
  words=[
   ("cup · board (CUP BORD)", "cupboard", "/ˈkʌbərd/", "silent P: KUB · erd", "a small cabinet for dishes", "The cups are in the *cupboard*.", ROOMC, [("🗄️", 470, 110, 150), ("☕", 700, 160, 110)], "point", "Word one. Cupboard. Cupboard. The P is silent. The cups are in the cupboard."),
   ("dra · wer (DRAH wer)", "drawer", "/drɔːr/", "1 part: DROR", "a box that slides out of a desk", "Check the top *drawer*.", ROOMC, [("🗃️", 470, 110, 150), ("🔑", 700, 170, 100)], "think", "Word two. Drawer. Drawer. Just one part. Check the top drawer."),
   ("plum · ber (PLUM BER)", "plumber", "/ˈplʌmər/", "silent B: PLUM · er", "a person who fixes water pipes", "We need a *plumber* today.", ROOMC, [("🔧", 470, 110, 140), ("🚿", 700, 140, 130)], "oops", "Word three. Plumber. Plumber. The B is silent. We need a plumber today."),
   ("laun · dry (LAWN DRY)", "laundry", "/ˈlɔːndri/", "2 parts: LAWN · dree", "clothes that need washing", "The *laundry* basket is full again.", ROOMC, [("🧺", 470, 110, 150), ("👕", 700, 160, 110)], "yay", "Word four. Laundry. Laundry. Clothes that need washing. The laundry basket is full again."),
   ("comb (B spoken)", "comb", "/koʊm/", "silent B: KOHM", "a tool to fix your hair", "Where's my *comb*?", ROOMC, [("🪮", 480, 110, 150), ("🪞", 700, 140, 130)], "speak", "Word five. Comb. Comb. The B is silent. Where's my comb?"),
  ]),
"f29_feelings": dict(chip="Feeling words 💗",
  hook="Stop saying these five feeling words wrong. Can you get them all?",
  end="How many did you get right? Tell me in the comments. Practice speaking every day on our website.",
  words=[
   ("an · xi · ous (ANKS ee us)", "anxious", "/ˈæŋkʃəs/", "2 parts: ANK · shus", "worried and nervous", "I feel *anxious* before exams.", ROOMC, [("😰", 480, 110, 140), ("📝", 700, 160, 110)], "oops", "Word one. Anxious. Anxious. Worried and nervous. I feel anxious before exams."),
   ("HO · nest", "honest", "/ˈɑːnɪst/", "silent H: ON · ist", "always telling the truth", "Thanks for being *honest* with me.", ROOMC, [("🤝", 480, 110, 140), ("💬", 700, 140, 120)], "speak", "Word two. Honest. Honest. The H is silent. Thanks for being honest with me."),
   ("JEE · lous", "jealous", "/ˈdʒeləs/", "2 parts: JEL · us", "upset because someone has what you want", "Don't be *jealous*, it's just a phone!", ROOMC, [("😒", 480, 110, 140), ("📱", 700, 150, 120)], "warn", "Word three. Jealous. Jealous. Don't be jealous, it's just a phone!"),
   ("em · bar · ras · SED", "embarrassed", "/ɪmˈberəst/", "ED sounds like T: im · BAIR · ust", "feeling silly in front of people", "I was so *embarrassed* when I fell.", ROOMC, [("😳", 480, 110, 140), ("🍌", 700, 190, 100)], "oops", "Word four. Embarrassed. Embarrassed. The E D sounds like T. I was so embarrassed when I fell."),
   ("ge · nu · INE (WINE)", "genuine", "/ˈdʒenjuɪn/", "ends in IN: JEN · yoo · in", "real and sincere", "Her smile was *genuine*.", ROOMC, [("😊", 480, 110, 140), ("💗", 700, 150, 110)], "yay", "Word five. Genuine. Genuine. It ends like in, not wine. Her smile was genuine."),
  ]),
}

# ---- Week 30 Nov to 06 Dec 2026 ----
SHOP = ("#FFF0F6", "#FFF8FB", "#E8D3BE")
NAT = ("#E3F7EA", "#F4FCF6", "#C9DDB8")
CITYC = ("#E2F3FF", "#F5FBFF", "#CFD8E3")
FIVE.update({
"f30_clothes": dict(chip="Clothes words 👕",
  hook="Can you say clothes? Five clothing words most learners get wrong. Let's test you!",
  end="How many did you get right? Comment your score. Hear every word with real audio on our website.",
  words=[
   ("clo · thes (2 parts)", "clothes", "/kloʊðz/", "1 part: KLOHZ", "things you wear", "I need new *clothes* for winter.", SHOP, [("👕", 470, 110, 140), ("👖", 700, 150, 120)], "think", "Word one. Clothes. Clothes. Just one part. I need new clothes for winter."),
   ("jew · el · ER · y", "jewelry", "/ˈdʒuːəlri/", "3 parts: JOO · ul · ree", "rings, necklaces and earrings", "She loves silver *jewelry*.", SHOP, [("💍", 470, 120, 140), ("📿", 700, 150, 120)], "yay", "Word two. Jewelry. Jewelry. Rings, necklaces and earrings. She loves silver jewelry."),
   ("SWEE · ter", "sweater", "/ˈswetɚ/", "sounds like SWET · er", "a warm top made of soft yarn", "Grab a *sweater*, it's cold outside.", SHOP, [("🧶", 470, 120, 140), ("❄️", 700, 140, 110)], "point", "Word three. Sweater. Sweater. It sounds like sweat. Grab a sweater, it's cold outside."),
   ("PA · ja · mas", "pajamas", "/pəˈdʒɑːməz/", "stress on 2: puh · JAH · muz", "clothes you sleep in", "Are you still in your *pajamas*?", SHOP, [("🛌", 470, 120, 140), ("🌙", 700, 130, 110)], "oops", "Word four. Pajamas. Pajamas. Stress the middle. Are you still in your pajamas?"),
   ("wool (WOOOL, like pool)", "wool", "/wʊl/", "short vowel, like FULL", "soft hair from sheep, used for clothes", "This scarf is made of *wool*.", SHOP, [("🐑", 470, 120, 140), ("🧣", 700, 150, 110)], "speak", "Word five. Wool. Wool. A short sound, like full. This scarf is made of wool."),
  ]),
"f01_time": dict(chip="Time words ⏰",
  hook="Time words quiz! Can you say February and twelfth without a mistake?",
  end="How many did you get right? Comment your score. Practice every hard sound on our website.",
  words=[
   ("hour (H spoken)", "hour", "/ˈaʊɚ/", "silent H: sounds like OUR", "sixty minutes", "The train leaves in an *hour*.", OFFC, [("⏳", 470, 110, 140), ("🚆", 700, 140, 120)], "point", "Word one. Hour. Hour. The H is silent. The train leaves in an hour."),
   ("Feb · YOO · ar · y", "February", "/ˈfebrueri/", "say the first R: FEB · roo · air · ee", "the second month of the year", "My birthday is in *February*.", OFFC, [("🎂", 470, 110, 140), ("📆", 700, 140, 120)], "yay", "Word two. February. February. Say the first R. My birthday is in February."),
   ("month (MONT)", "month", "/mʌnθ/", "ends with TH: MUNTH", "about thirty days", "I go there once a *month*.", OFFC, [("🗓️", 470, 110, 140), ("🔁", 700, 150, 110)], "think", "Word three. Month. Month. Finish with T H. I go there once a month."),
   ("twelf (no TH)", "twelfth", "/twelfθ/", "end with F plus TH: TWELFTH", "number 12 in order", "Today is the *twelfth* of May.", OFFC, [("1️⃣", 470, 110, 120), ("2️⃣", 600, 110, 120), ("🥇", 740, 150, 100)], "warn", "Word four. Twelfth. Twelfth. End with F and T H. Today is the twelfth of May."),
   ("ca · LEN · dar", "calendar", "/ˈkæləndɚ/", "stress on 1: KAL · un · der", "a chart of days and months", "Put it in your *calendar*.", OFFC, [("📅", 470, 110, 150), ("✏️", 700, 150, 110)], "point", "Word five. Calendar. Calendar. Stress the first part. Put it in your calendar."),
  ]),
"f02_nature": dict(chip="Nature words 🏔️",
  hook="Hikers say these five nature words wrong. Can you get them all right?",
  end="How many did you get right? Comment below. Practice the tricky sounds with real audio on our website.",
  words=[
   ("GLASS · ee · er", "glacier", "/ˈɡleɪʃɚ/", "US: GLAY · sher", "a huge river of ice", "That *glacier* is melting fast.", NAT, [("🧊", 470, 110, 140), ("🏔️", 700, 110, 140)], "yay", "Word one. Glacier. Glacier. In the US, GLAY sher. That glacier is melting fast."),
   ("breath (for the verb)", "breathe", "/briːð/", "long EE plus soft TH: BREETHE", "take air in and out", "Just relax and *breathe*.", NAT, [("🌬️", 470, 110, 140), ("🌿", 700, 150, 110)], "listen", "Word two. Breathe. Breathe. The verb has a long E. Just relax and breathe."),
   ("cli · MATE", "climate", "/ˈklaɪmət/", "ends like IT: KLY · mit", "the usual weather of a place", "The *climate* here is mild.", NAT, [("🌡️", 470, 110, 140), ("🌍", 700, 140, 120)], "think", "Word three. Climate. Climate. It ends like it. The climate here is mild."),
   ("moun · TAIN", "mountain", "/ˈmaʊntən/", "2 parts: MOUN · tn", "a very high hill", "That *mountain* is covered in snow.", NAT, [("🏔️", 470, 90, 160), ("🥾", 700, 170, 100)], "point", "Word four. Mountain. Mountain. That mountain is covered in snow."),
   ("deb · RISS (S spoken)", "debris", "/dəˈbriː/", "silent S: duh · BREE", "broken pieces left after a storm", "The storm left *debris* on the road.", NAT, [("🌪️", 470, 110, 140), ("🪵", 700, 160, 110)], "warn", "Word five. Debris. Debris. The S is silent. The storm left debris on the road."),
  ]),
"f03_tech": dict(chip="Tech words 💻",
  hook="Ninety percent of people say these tech words wrong. Are you one of them?",
  end="How many did you get right? Comment your score. Learn English for tech jobs on our website.",
  words=[
   ("ca · CHE (ka SHAY)", "cache", "/kæʃ/", "1 part: sounds like CASH", "saved data that loads things faster", "Clear the *cache* and try again.", OFFC, [("💻", 470, 110, 140), ("🧹", 700, 150, 110)], "point", "Word one. Cache. Cache. It sounds like cash. Clear the cache and try again."),
   ("al · go · RITH · m", "algorithm", "/ˈælɡərɪðəm/", "stress on 1: AL · guh · rith · um", "a set of steps a computer follows", "The *algorithm* shows you new videos.", OFFC, [("🤖", 470, 110, 140), ("📱", 700, 150, 120)], "think", "Word two. Algorithm. Algorithm. Stress the first part. The algorithm shows you new videos."),
   ("ROO · ter (US)", "router", "/ˈraʊtɚ/", "US: ROW · ter, like OW", "the box that gives you internet", "Did you restart the *router*?", OFFC, [("📶", 470, 110, 140), ("🔌", 700, 150, 110)], "oops", "Word three. Router. Router. In the US it rhymes with outer. Did you restart the router?"),
   ("TECH · no · lo · gy", "technology", "/tekˈnɑːlədʒi/", "stress on 2: tek · NAH · luh · jee", "machines and tools made with science", "*Technology* changes so fast.", OFFC, [("🔬", 470, 110, 140), ("🚀", 700, 140, 120)], "yay", "Word four. Technology. Technology. Stress the second part. Technology changes so fast."),
   ("ar · CHEEV", "archive", "/ˈɑːrkaɪv/", "CH sounds like K: AR · kive", "a place to store old files", "Old photos go in the *archive*.", OFFC, [("🗄️", 470, 110, 140), ("📧", 700, 150, 110)], "speak", "Word five. Archive. Archive. C H sounds like K. Old photos go in the archive."),
  ]),
"f04_body": dict(chip="Body words 🖐️",
  hook="Silent letter trap! Five body words that almost everyone says wrong. Ready?",
  end="How many did you get right? Comment below. Practice silent letters with real audio on our website.",
  words=[
   ("thumb (B spoken)", "thumb", "/θʌm/", "silent B: THUM", "the short thick finger", "Give me a *thumbs* up!", CLIN, [("👍", 470, 110, 150), ("✨", 700, 150, 100)], "yay", "Word one. Thumb. Thumb. The B is silent. Give me a thumbs up!"),
   ("w · rist (WUH rist)", "wrist", "/rɪst/", "silent W: RIST", "the joint between hand and arm", "I wear my watch on my left *wrist*.", CLIN, [("⌚", 470, 110, 150), ("✋", 700, 150, 110)], "point", "Word two. Wrist. Wrist. The W is silent. I wear my watch on my left wrist."),
   ("calf (L spoken)", "calf", "/kæf/", "silent L: KAF", "the back of your lower leg", "My *calf* hurts after running.", CLIN, [("🏃", 470, 110, 140), ("🦵", 700, 150, 120)], "oops", "Word three. Calf. Calf. The L is silent. My calf hurts after running."),
   ("ton · GUE (TONG yoo)", "tongue", "/tʌŋ/", "1 part: TUNG", "the soft part in your mouth for tasting", "Don't burn your *tongue*, it's hot!", CLIN, [("👅", 470, 110, 140), ("🍜", 700, 150, 120)], "warn", "Word four. Tongue. Tongue. Just one part. Don't burn your tongue, it's hot!"),
   ("k · nuck · le", "knuckle", "/ˈnʌkəl/", "silent K: NUK · ul", "the joint in the middle of a finger", "He cracked his *knuckles*.", CLIN, [("✊", 470, 110, 150), ("💥", 700, 150, 100)], "think", "Word five. Knuckle. Knuckle. The K is silent. He cracked his knuckles."),
  ]),
"f05_city": dict(chip="City words 🏙️",
  hook="Can you say restaurant? Five city words that tourists say wrong. Try it!",
  end="How many did you get right? Comment your score. Practice speaking for your trips on our website.",
  words=[
   ("res · tau · rant (4 parts)", "restaurant", "/ˈrestərɑːnt/", "3 parts: RES · tuh · rahnt", "a place to buy and eat meals", "Let's try that new *restaurant*.", CITYC, [("🍽️", 470, 110, 140), ("🏪", 700, 120, 130)], "speak", "Word one. Restaurant. Restaurant. Just three parts. Let's try that new restaurant."),
   ("LIE · berry", "library", "/ˈlaɪbreri/", "say the first R: LIE · brair · ee", "a place to borrow books", "I study at the *library*.", CITYC, [("📚", 470, 110, 140), ("🏛️", 700, 120, 130)], "think", "Word two. Library. Library. Say both R sounds. I study at the library."),
   ("buf · FET (T spoken)", "buffet", "/bəˈfeɪ/", "silent T: buh · FAY", "a meal where you serve yourself", "The hotel has a breakfast *buffet*.", CITYC, [("🥐", 470, 120, 140), ("🍳", 700, 150, 120)], "yay", "Word three. Buffet. Buffet. The T is silent. The hotel has a breakfast buffet."),
   ("bou · le · VARD", "boulevard", "/ˈbʊləvɑːrd/", "stress on 1: BOOL · uh · vard", "a wide city street with trees", "The café is on Main *Boulevard*.", CITYC, [("🌳", 470, 110, 140), ("🚗", 700, 160, 110)], "point", "Word four. Boulevard. Boulevard. Stress the first part. The café is on Main Boulevard."),
   ("sub · URB", "suburb", "/ˈsʌbɝːb/", "stress on 1: SUB · urb", "a quiet area outside the city center", "They moved to a quiet *suburb*.", CITYC, [("🏡", 470, 110, 140), ("🌲", 700, 150, 110)], "wave", "Word five. Suburb. Suburb. Stress the first part. They moved to a quiet suburb."),
  ]),
"f06_hardest": dict(chip="Hardest words 🤯",
  hook="The five hardest English words to say. Nobody gets all five. Can you?",
  end="How many did you get right? Comment your score. Train your pronunciation every day on our website.",
  words=[
   ("co · lo · nel", "colonel", "/ˈkɝːnəl/", "sounds like KERNEL", "a high rank in the army", "The *colonel* gave the order.", ROOMC, [("🎖️", 470, 110, 140), ("🌽", 700, 150, 110)], "oops", "Word one. Colonel. Colonel. It sounds like kernel. The colonel gave the order."),
   ("que · ue (KWEE way)", "queue", "/kjuː/", "1 sound: KYOO, like the letter Q", "a line of people waiting", "Please join the *queue*.", ROOMC, [("🧍", 460, 120, 120), ("🧍", 560, 120, 120), ("🧍", 660, 120, 120)], "point", "Word two. Queue. Queue. Just like the letter Q. Please join the queue."),
   ("CHOY · er", "choir", "/ˈkwaɪɚ/", "starts with KW: KWIRE", "a group of singers", "She sings in a *choir*.", ROOMC, [("🎶", 470, 110, 140), ("🎤", 700, 150, 120)], "listen", "Word three. Choir. Choir. It starts with K W. She sings in a choir."),
   ("EP · i · tome", "epitome", "/ɪˈpɪtəmi/", "4 parts: ih · PIT · uh · mee", "the perfect example of something", "He is the *epitome* of calm.", ROOMC, [("🏆", 470, 110, 140), ("😌", 700, 150, 110)], "think", "Word four. Epitome. Epitome. Four parts. He is the epitome of calm."),
   ("sub · tle (B spoken)", "subtle", "/ˈsʌtəl/", "silent B: SUT · ul", "small and not easy to notice", "There's a *subtle* difference.", ROOMC, [("🔍", 470, 110, 140), ("🤏", 700, 150, 110)], "warn", "Word five. Subtle. Subtle. The B is silent. There's a subtle difference."),
  ]),
})
# Week 07 to 13 Dec 2026, theme 2 FOOD (CURRICULUM.md). Seven food angles, no word used before.
BAKE = ("#FFF1E0", "#FFF9F2", "#E8C9A8")
GREEN = ("#E9F9E4", "#F6FFF3", "#CFE3C2")
DRINK = ("#E6F4FF", "#F6FBFF", "#D6CFC4")
SPICE = ("#FFEBDD", "#FFF7F1", "#E2C2A2")
TASTE = ("#FCE9FF", "#FEF7FF", "#E3CDB8")
FIVE.update({
"f07_kitchen": dict(chip="Kitchen words 🍳",
  hook="Can you say oven? Five kitchen words almost everyone says wrong. Test yourself!",
  end="How many did you get right? Comment your score. Practice every English sound with IPA and real audio on our website.",
  words=[
   ("k · nife (K spoken)", "knife", "/naɪf/", "silent K: NIFE", "a tool with a blade for cutting", "Can you pass me the bread *knife*?", KIT, [("🔪", 470, 110, 140), ("🍞", 700, 150, 120)], "warn", "Word one. Knife. Knife. The K is silent. Can you pass me the bread knife?"),
   ("OH · ven", "oven", "/ˈʌvən/", "2 parts: UH · vun", "the hot box where you bake food", "Preheat the *oven* first.", KIT, [("🔥", 470, 110, 140), ("🧤", 700, 150, 110)], "point", "Word two. Oven. Oven. It starts like up, not oh. Preheat the oven first."),
   ("spa · TU · la", "spatula", "/ˈspætʃələ/", "stress on 1: SPACH · uh · luh", "a flat tool for flipping food", "Flip the pancake with a *spatula*.", KIT, [("🥞", 470, 110, 140), ("🍳", 700, 150, 120)], "yay", "Word three. Spatula. Spatula. Stress the first part. Flip the pancake with a spatula."),
   ("co · LAN · der", "colander", "/ˈkʌləndɚ/", "stress on 1: KUL · un · der", "a bowl with holes for draining water", "Drain the pasta in the *colander*.", KIT, [("🍝", 470, 110, 140), ("💧", 700, 150, 100)], "think", "Word four. Colander. Colander. Stress the first part. Drain the pasta in the colander."),
   ("lad · dle (like ladder)", "ladle", "/ˈleɪdəl/", "2 parts: LAY · dul", "a big deep spoon for soup", "Use the *ladle* to serve the soup.", KIT, [("🥣", 470, 110, 140), ("🍲", 700, 150, 120)], "speak", "Word five. Ladle. Ladle. It sounds like lay dull. Use the ladle to serve the soup."),
  ]),
"f08_fruit": dict(chip="Fruit words 🍓",
  hook="Raspberry has a silent letter! Five fruit words, can you get five out of five?",
  end="How many did you get right? Tell me in the comments. Hear every sound with IPA on our website.",
  words=[
   ("rasp · berry (P spoken)", "raspberry", "/ˈræzberi/", "silent P: RAZ · bair · ee", "a small soft red berry", "I love *raspberry* jam on toast.", GREEN, [("🍓", 470, 110, 140), ("🫙", 700, 150, 110)], "oops", "Word one. Raspberry. Raspberry. The P is silent. I love raspberry jam on toast."),
   ("pear (like PEER)", "pear", "/per/", "sounds like PAIR", "a sweet fruit, wide at the bottom", "This *pear* is so juicy.", GREEN, [("🍐", 470, 110, 150), ("✨", 700, 150, 100)], "point", "Word two. Pear. Pear. It sounds like pair. This pear is so juicy."),
   ("A · vo · ca · do", "avocado", "/ˌævəˈkɑːdoʊ/", "stress on 3: av · uh · KAH · doh", "a green fruit with a big seed", "Mash the *avocado* with a fork.", GREEN, [("🥑", 470, 110, 150), ("🍴", 700, 150, 110)], "yay", "Word three. Avocado. Avocado. Stress the third part. Mash the avocado with a fork."),
   ("a · PRI · cot", "apricot", "/ˈæprɪkɑːt/", "stress on 1: AP · rih · kot", "a small soft orange fruit", "Dried *apricots* make a great snack.", GREEN, [("🍑", 470, 110, 140), ("🎒", 700, 150, 110)], "think", "Word four. Apricot. Apricot. Stress the first part. Dried apricots make a great snack."),
   ("POME · gra · nate", "pomegranate", "/ˈpɑːməɡrænɪt/", "4 parts: POM · uh · gran · it", "a red fruit full of tiny seeds", "Open the *pomegranate* over a bowl.", GREEN, [("🔴", 470, 120, 130), ("🥣", 700, 150, 110)], "warn", "Word five. Pomegranate. Pomegranate. Four parts. Open the pomegranate over a bowl."),
  ]),
"f09_veggies": dict(chip="Vegetable words 🥦",
  hook="You've said these five vegetable words wrong your whole life. Can you get five out of five?",
  end="How many did you get right? Comment your score. Train your pronunciation every day on our website.",
  words=[
   ("PO · ta · to", "potato", "/pəˈteɪtoʊ/", "stress on 2: puh · TAY · toh", "a round vegetable that grows underground", "One baked *potato* with butter.", GREEN, [("🥔", 470, 110, 150), ("🧈", 700, 150, 110)], "point", "Word one. Potato. Potato. Stress the middle part. One baked potato with butter."),
   ("OH · ni · on", "onion", "/ˈʌnjən/", "2 parts: UN · yun", "a round vegetable that makes you cry", "Chopping an *onion* makes me cry.", GREEN, [("🧅", 470, 110, 150), ("😭", 700, 150, 110)], "oops", "Word two. Onion. Onion. It starts like up. Chopping an onion makes me cry."),
   ("broc · CO · li", "broccoli", "/ˈbrɑːkəli/", "stress on 1: BRAH · kuh · lee", "a green vegetable like a small tree", "Steam the *broccoli* for five minutes.", GREEN, [("🥦", 470, 110, 150), ("♨️", 700, 150, 100)], "yay", "Word three. Broccoli. Broccoli. Stress the first part. Steam the broccoli for five minutes."),
   ("cau · li · FLOW · er", "cauliflower", "/ˈkɑːliflaʊɚ/", "stress on 1: KAH · lee · flow · er", "a white vegetable like broccoli", "*Cauliflower* rice is easy to make.", GREEN, [("🥬", 470, 110, 140), ("🍚", 700, 150, 110)], "think", "Word four. Cauliflower. Cauliflower. Stress the first part. Cauliflower rice is easy to make."),
   ("mush · ROOM", "mushroom", "/ˈmʌʃruːm/", "stress on 1: MUSH · room", "a small soft plant with a cap", "Add *mushrooms* to the pizza.", GREEN, [("🍄", 470, 110, 150), ("🍕", 700, 150, 120)], "speak", "Word five. Mushroom. Mushroom. Stress the first part. Add mushrooms to the pizza."),
  ]),
"f10_drinks": dict(chip="Drink words ☕",
  hook="Stop saying expresso! Five drink words people say wrong. How many can you get?",
  end="How many did you get right? Comment below. Practice ordering out loud with our speaking games on the website.",
  words=[
   ("ex · PRES · so", "espresso", "/eˈspresoʊ/", "no X: eh · SPRESS · oh", "a small strong coffee", "One double *espresso*, please.", DRINK, [("☕", 470, 110, 140), ("⚡", 700, 150, 100)], "warn", "Word one. Espresso. Espresso. There's no X sound. One double espresso, please."),
   ("bev · ER · age", "beverage", "/ˈbevərɪdʒ/", "stress on 1: BEV · er · ij", "any drink", "Snacks and *beverages* are on the table.", DRINK, [("🥤", 470, 110, 140), ("🧃", 700, 150, 110)], "point", "Word two. Beverage. Beverage. Stress the first part. Snacks and beverages are on the table."),
   ("smoo · thie (T sound)", "smoothie", "/ˈsmuːði/", "soft TH: SMOO · thee", "a thick cold drink of blended fruit", "I make a *smoothie* every morning.", DRINK, [("🍹", 470, 110, 140), ("🍌", 700, 150, 110)], "yay", "Word three. Smoothie. Smoothie. Use a soft T H. I make a smoothie every morning."),
   ("MAH · cha", "matcha", "/ˈmætʃə/", "like MATCH: MATCH · uh", "a bright green tea powder", "An iced *matcha*, no sugar.", DRINK, [("🍵", 470, 110, 140), ("🧊", 700, 150, 100)], "think", "Word four. Matcha. Matcha. It starts like match. An iced matcha, no sugar."),
   ("ju · ice (2 parts)", "juice", "/dʒuːs/", "1 part: JOOS", "the liquid from fruit", "Fresh orange *juice*, no ice.", DRINK, [("🍊", 470, 110, 140), ("🧊", 700, 150, 100)], "speak", "Word five. Juice. Juice. Just one part. Fresh orange juice, no ice."),
  ]),
"f11_spices": dict(chip="Flavor words 🌿",
  hook="Can you say Worcestershire? Five flavor words that even chefs get wrong. Try it!",
  end="How many did you get right? Comment your score. Practice every hard sound with real audio on our website.",
  words=[
   ("Herb (H spoken, US)", "herb", "/ɝːb/", "US silent H: URB", "a plant leaf used for flavor", "Add a fresh *herb* at the end.", SPICE, [("🌿", 470, 110, 150), ("🥘", 700, 150, 120)], "oops", "Word one. Herb. Herb. In American English, the H is silent. Add a fresh herb at the end."),
   ("cin · NA · mon", "cinnamon", "/ˈsɪnəmən/", "stress on 1: SIN · uh · mun", "a sweet brown spice", "A little *cinnamon* on my oatmeal.", SPICE, [("🟤", 470, 120, 120), ("🥣", 700, 150, 120)], "point", "Word two. Cinnamon. Cinnamon. Stress the first part. A little cinnamon on my oatmeal."),
   ("vi · NE · gar", "vinegar", "/ˈvɪnɪɡɚ/", "stress on 1: VIN · ih · ger", "a sour liquid for salads and pickles", "Mix oil and *vinegar* for the salad.", SPICE, [("🫙", 470, 110, 140), ("🥗", 700, 150, 120)], "think", "Word three. Vinegar. Vinegar. Stress the first part. Mix oil and vinegar for the salad."),
   ("o · re · GA · no", "oregano", "/əˈreɡənoʊ/", "US stress on 2: uh · REG · uh · noh", "a herb used on pizza", "Sprinkle *oregano* on top.", SPICE, [("🍕", 470, 110, 140), ("🌿", 700, 150, 110)], "yay", "Word four. Oregano. Oregano. In American English, stress the second part. Sprinkle oregano on top."),
   ("wor · ces · ter · shire", "Worcestershire", "/ˈwʊstɚʃɚ/", "3 parts: WUSS · ter · sher", "a dark sauce from England", "A splash of *Worcestershire* sauce.", SPICE, [("🍶", 470, 110, 140), ("🤯", 700, 150, 110)], "warn", "Word five. Worcestershire. Worcestershire. Only three parts. A splash of Worcestershire sauce."),
  ]),
"f12_bakery": dict(chip="Bakery words 🥐",
  hook="Bakers hear these five words wrong every morning. Can you say croissant?",
  end="How many did you get right? Comment your score. Practice speaking for real life on our website.",
  words=[
   ("crois · sant (KWAH sahn)", "croissant", "/krəˈsɑːnt/", "US: kruh · SAHNT", "a soft curved buttery bread", "A warm *croissant* and a coffee.", BAKE, [("🥐", 470, 110, 150), ("☕", 700, 150, 110)], "yay", "Word one. Croissant. Croissant. In American English, kruh sahnt. A warm croissant and a coffee."),
   ("ba · GEL", "bagel", "/ˈbeɪɡəl/", "stress on 1: BAY · gul", "a round bread with a hole", "A toasted *bagel* with butter, please.", BAKE, [("🥯", 470, 110, 150), ("🧀", 700, 150, 110)], "point", "Word two. Bagel. Bagel. It starts with bay. A toasted bagel with butter, please."),
   ("ce · re · AL", "cereal", "/ˈsɪriəl/", "sounds like SERIAL: SEER · ee · ul", "dry grains you eat with milk", "Kids love *cereal* with fruit on top.", BAKE, [("🥣", 470, 110, 140), ("🥛", 700, 150, 120)], "think", "Word three. Cereal. Cereal. It sounds like serial. Kids love cereal with fruit on top."),
   ("bis · cu · it (3 parts)", "biscuit", "/ˈbɪskɪt/", "silent U: BIS · kit", "a small baked bread or cookie", "Grandma's *biscuits* are the best.", BAKE, [("🍪", 470, 110, 140), ("🍵", 700, 150, 110)], "oops", "Word four. Biscuit. Biscuit. The U is silent. Grandma's biscuits are the best."),
   ("dough (DOW, like cow)", "dough", "/doʊ/", "silent GH: DOH", "the soft mix before you bake bread", "Let the *dough* rest for an hour.", BAKE, [("🫓", 470, 110, 140), ("⏳", 700, 150, 110)], "warn", "Word five. Dough. Dough. The G H is silent. Let the dough rest for an hour."),
  ]),
"f13_taste": dict(chip="Taste words 😋",
  hook="Tough, sour, crumb. Five taste words that trick everyone. Ready for the test?",
  end="How many did you get right? Comment below. Practice silent letters with IPA and real audio on our website.",
  words=[
   ("so · ur (SOOR)", "sour", "/ˈsaʊɚ/", "sounds like SOW · er", "the taste of lemon", "These candies are really *sour*.", TASTE, [("🍋", 470, 110, 150), ("😖", 700, 150, 110)], "oops", "Word one. Sour. Sour. It sounds like power. These candies are really sour."),
   ("sa · VOR · y", "savory", "/ˈseɪvəri/", "stress on 1: SAY · vuh · ree", "salty or spicy, not sweet", "I prefer *savory* snacks.", TASTE, [("🥨", 470, 110, 140), ("🧂", 700, 150, 110)], "point", "Word two. Savory. Savory. Stress the first part. I prefer savory snacks."),
   ("to · ugh (TOOG)", "tough", "/tʌf/", "GH = F: TUFF", "hard to cut or chew", "This steak is too *tough*.", TASTE, [("🥩", 470, 110, 140), ("😬", 700, 150, 110)], "think", "Word three. Tough. Tough. The G H sounds like F. This steak is too tough."),
   ("E · di · BLE (BULL)", "edible", "/ˈedəbəl/", "3 parts: ED · uh · bul", "safe to eat", "Is this flower *edible*?", TASTE, [("🌸", 470, 110, 140), ("🤔", 700, 150, 110)], "yay", "Word four. Edible. Edible. Three parts. Is this flower edible?"),
   ("crumb (B spoken)", "crumb", "/krʌm/", "silent B: KRUM", "a tiny piece of bread", "There are *crumbs* all over the sofa!", TASTE, [("🍞", 470, 110, 140), ("🛋️", 700, 150, 120)], "warn", "Word five. Crumb. Crumb. The B is silent. There are crumbs all over the sofa!"),
  ]),
})

# Week 14 to 20 Dec 2026 (themes rotate day by day)
def _w(n, wrong, word, ipa, parts, mean, ex, bg, items, pose, say):
    num = ["one", "two", "three", "four", "five"][n - 1]
    return (wrong, word, ipa, parts, mean, ex, bg, items, pose, f"Word {num}. {word.capitalize()}. {word.capitalize()}. {say}")
def _five(chip, hook, end, bg, rows):
    return dict(chip=chip, hook=hook, end=end, words=[_w(i + 1, r[0], r[1], r[2], r[3], r[4], r[5], bg, [(r[6], 470, 110, 150), (r[7], 700, 155, 115)], r[8], r[9]) for i, r in enumerate(rows)])
SCH = ("#E9F4FF", "#F7FBFF", "#E2C9A8")
FIVE.update({
"f14_school": _five("School words ✏️", "Teachers hear these five school words wrong all the time. Can you get five out of five?",
  "How many did you get right? Comment your score. Practice every English sound with real audio on our website.", SCH, [
  ("SKIS · sors (C spoken)", "scissors", "/ˈsɪzərz/", "silent C: SIZ · erz", "a tool that cuts paper", "Can I borrow your *scissors*?", "✂️", "📄", "point", "The C is silent. Can I borrow your scissors?"),
  ("pro · NOUN · ciation", "pronunciation", "/prəˌnʌnsiˈeɪʃən/", "say NUN: pruh · nun · see · AY · shun", "the way you say a word", "Your *pronunciation* is getting better.", "🗣️", "👂", "speak", "Say nun, not noun. Your pronunciation is getting better."),
  ("PU · sycology (P spoken)", "psychology", "/saɪˈkɑːlədʒi/", "silent P: sai · KAH · luh · jee", "the study of the mind", "She studies *psychology* at college.", "🧠", "📚", "think", "The P is silent. She studies psychology at college."),
  ("as · SIG · nment", "assignment", "/əˈsaɪnmənt/", "silent G: uh · SINE · ment", "work your teacher gives you", "The *assignment* is due on Monday.", "📝", "📅", "warn", "The G is silent. The assignment is due on Monday."),
  ("the · SIS (like this)", "thesis", "/ˈθiːsɪs/", "2 parts: THEE · sis", "a long research paper", "I'm writing my final *thesis*.", "📄", "🎓", "yay", "The first part sounds like thee. I'm writing my final thesis."),
]),
"f15_shopping": _five("Shopping words 🛒", "Stop saying these five shopping words wrong. Can you pass the checkout test?",
  "How many did you get right? Tell me in the comments. Hear every word with real audio on our website.", ("#FFF4D6", "#FFFBEF", "#E8D3BE"), [
  ("re · CEIPT (P spoken)", "receipt", "/rɪˈsiːt/", "silent P: rih · SEET", "paper that shows what you paid", "Keep the *receipt*, just in case.", "🧾", "🛍️", "point", "The P is silent. Keep the receipt, just in case."),
  ("coo · PONG", "coupon", "/ˈkuːpɑːn/", "stress on 1: KOO · pahn", "a ticket that gives a discount", "I have a *coupon* for ten percent off.", "🎟️", "💲", "yay", "Stress the first part. I have a coupon for ten percent off."),
  ("AY · sle (S spoken)", "aisle", "/aɪl/", "silent S: sounds like I'LL", "a walking space between shelves", "Rice is in *aisle* three.", "🛒", "🥫", "point", "The S is silent. Rice is in aisle three."),
  ("bar · GAIN (like again)", "bargain", "/ˈbɑːrɡən/", "2 parts: BAR · gun", "something cheaper than usual", "Five dollars? What a *bargain*!", "🏷️", "🤑", "yay", "The end sounds like gun. Five dollars? What a bargain!"),
  ("CASH · er", "cashier", "/kæˈʃɪr/", "stress on 2: ka · SHEER", "the person who takes your money", "Please pay the *cashier* over there.", "💵", "🏪", "speak", "Stress the second part. Please pay the cashier over there."),
]),
"f16_transport": _five("City transport words 🚲", "These five transport words trick almost every learner. Are you ready?",
  "How many did you get right? Write your score. Train your ear with real audio on our website.", ("#E2F3FF", "#F5FBFF", "#CFD8E3"), [
  ("ve · HI · cle (loud H)", "vehicle", "/ˈviːəkəl/", "quiet H: VEE · uh · kul", "anything that carries people on roads", "No *vehicles* beyond this point.", "🚚", "🚗", "warn", "Keep the H quiet. No vehicles beyond this point."),
  ("BAI · sai · kel", "bicycle", "/ˈbaɪsɪkəl/", "ends in SICK: BAI · sih · kul", "two wheels and pedals", "I ride my *bicycle* to the market.", "🚲", "🧺", "yay", "Cycle changes inside bicycle. I ride my bicycle to the market."),
  ("ROU · te (2 parts)", "route", "/ruːt/", "1 part: ROOT (also ROWT)", "the way from one place to another", "Which *route* is the fastest?", "🗺️", "📍", "think", "It is just one part. Which route is the fastest?"),
  ("IN · ter · sec · tion", "intersection", "/ˌɪntərˈsekʃən/", "stress on SEC: in · ter · SEK · shun", "where two roads cross", "Turn left at the next *intersection*.", "🚦", "↩️", "point", "Stress the sec part. Turn left at the next intersection."),
  ("mo · tor · SICK · le", "motorcycle", "/ˈmoʊtərˌsaɪkəl/", "SIGH again: MOH · ter · sai · kul", "a two wheeled bike with an engine", "He wears a helmet on his *motorcycle*.", "🏍️", "⛑️", "speak", "Here cycle sounds normal. He wears a helmet on his motorcycle."),
]),
"f17_freetime": _five("Free time words ⛵", "Can you say yacht? Five free time words that fool almost everyone.",
  "How many did you get right? Comment your score. Practice speaking every day on our website.", ("#E6FFF4", "#F6FFFB", "#CFE7DC"), [
  ("YACH · t (CH spoken)", "yacht", "/jɑːt/", "silent CH: YAHT", "a boat for fun", "They spent the day on a *yacht*.", "⛵", "🌊", "yay", "The C H is silent. They spent the day on a yacht."),
  ("BAL · let (T spoken)", "ballet", "/bæˈleɪ/", "silent T: ba · LAY", "dance that tells a story", "My sister takes *ballet* classes.", "🩰", "🎶", "speak", "The T is silent. My sister takes ballet classes."),
  ("u · KU · le · le", "ukulele", "/ˌjuːkəˈleɪli/", "4 parts: yoo · kuh · LAY · lee", "a small guitar", "I'm learning to play the *ukulele*.", "🎸", "🌺", "yay", "Stress lay. I'm learning to play the ukulele."),
  ("LAY · sure", "leisure", "/ˈliːʒər/", "US: LEE · zher (UK: LEZH · er)", "time when you are free", "What do you do in your *leisure* time?", "🛋️", "📖", "think", "In American English it starts with lee. What do you do in your leisure time?"),
  ("BOW (like cow) · ling", "bowling", "/ˈboʊlɪŋ/", "OH sound: BOH · ling", "a game with a ball and ten pins", "Let's go *bowling* this weekend.", "🎳", "👟", "point", "It rhymes with rolling. Let's go bowling this weekend."),
]),
"f18_travel": _five("Travel words 🧳", "You say these five travel words wrong at the airport. Let's check!",
  "How many did you get right? Comment below. Practice real travel English on our website.", ("#FFEFE0", "#FFF9F2", "#E8C9A8"), [
  ("lug · GAYJ", "luggage", "/ˈlʌɡɪdʒ/", "2 parts: LUG · ij", "the bags you travel with", "My *luggage* is too heavy.", "🧳", "⚖️", "oops", "The end sounds like ij. My luggage is too heavy."),
  ("i · ti · NER · ary", "itinerary", "/aɪˈtɪnəreri/", "stress on TIN: ai · TIN · uh · rair · ee", "the plan for your trip", "I'll send you our *itinerary*.", "🗓️", "✈️", "point", "Stress the tin part. I'll send you our itinerary."),
  ("pas · SEN · ger", "passenger", "/ˈpæsəndʒər/", "stress on 1: PAS · un · jer", "a person who rides, not drives", "Every *passenger* needs a ticket.", "🚌", "🎫", "speak", "Stress the first part. Every passenger needs a ticket."),
  ("SOU · ve · nir", "souvenir", "/ˌsuːvəˈnɪr/", "stress at the end: soo · vuh · NEER", "a small gift to remember a place", "I bought a *souvenir* for my mom.", "🗽", "🎁", "yay", "Stress the end. I bought a souvenir for my mom."),
  ("CRU · ise (2 parts)", "cruise", "/kruːz/", "1 part: KROOZ", "a holiday on a big ship", "Their dream is a long *cruise*.", "🚢", "🌅", "think", "It rhymes with shoes. Their dream is a long cruise."),
]),
"f19_health": _five("Health words 🌡️", "Can you tell a doctor these five words correctly? Take the test.",
  "How many did you get right? Write your score. Practice every English sound on our website.", ("#E6FFF4", "#F6FFFB", "#CFE7DC"), [
  ("ATCH (like catch)", "ache", "/eɪk/", "CH sounds like K: AYK", "a dull pain that stays", "I have an *ache* in my back.", "🤕", "🔙", "oops", "The C H sounds like K. I have an ache in my back."),
  ("BRU · ise (2 parts)", "bruise", "/bruːz/", "1 part: BROOZ", "a blue mark after a bump", "How did you get that *bruise*?", "🦵", "🔵", "think", "It is just one part. How did you get that bruise?"),
  ("FEH · ver", "fever", "/ˈfiːvər/", "long E: FEE · ver", "a body that is too hot", "The baby has a slight *fever*.", "🌡️", "🥵", "warn", "The first E is long. The baby has a slight fever."),
  ("PUH · neumonia (P spoken)", "pneumonia", "/nuːˈmoʊnjə/", "silent P: noo · MOH · nyuh", "a serious lung infection", "He is recovering from *pneumonia*.", "🫁", "🏥", "listen", "The P is silent. He is recovering from pneumonia."),
  ("VIT · amin (UK style only)", "vitamin", "/ˈvaɪtəmɪn/", "US: VAI · tuh · min", "something healthy your body needs", "Oranges are full of *vitamin* C.", "🍊", "💊", "yay", "In American English it starts with vie. Oranges are full of vitamin C."),
]),
"f20_people": _five("People words 💗", "Five people and feeling words that learners get wrong. How about you?",
  "How many did you get right? Tell me in the comments. Practice speaking every day on our website.", ("#FFE9F4", "#FFF7FB", "#E8D3BE"), [
  ("ex · HAUS · ted (loud H)", "exhausted", "/ɪɡˈzɔːstɪd/", "silent H: ig · ZAW · stid", "very, very tired", "I'm completely *exhausted* today.", "😩", "🛏️", "oops", "The H is silent. I'm completely exhausted today."),
  ("NEP · hew", "nephew", "/ˈnefjuː/", "PH sounds like F: NEF · yoo", "the son of your brother or sister", "My *nephew* just started to walk.", "👦", "🧸", "yay", "P H sounds like F. My nephew just started to walk."),
  ("NAI · ece", "niece", "/niːs/", "1 part: NEECE", "the daughter of your brother or sister", "My *niece* loves drawing foxes.", "👧", "🖍️", "point", "It rhymes with piece. My niece loves drawing foxes."),
  ("ac · QUA · intance", "acquaintance", "/əˈkweɪntəns/", "3 parts: uh · KWAYN · tunss", "someone you know a little", "He is just an *acquaintance*, not a close friend.", "🤝", "🙂", "speak", "Stress the middle. He is just an acquaintance, not a close friend."),
  ("en · thu · SI · as · tic", "enthusiastic", "/ɪnˌθuːziˈæstɪk/", "stress on AS: in · thoo · zee · AS · tik", "very excited and interested", "The whole team is *enthusiastic* about it.", "🤩", "🎉", "yay", "Stress the as part. The whole team is enthusiastic about it."),
]),
})

# Week 21 to 27 Dec 2026 (themes rotate day by day)
FIVE.update({
"w1221_work": _five("Work words 💼", "Your new colleagues hear these five work words wrong. Can you get five out of five?",
  "How many did you get right? Comment your score. Practice work English with real audio on our website.", ("#F1E8FF", "#FBF7FF", "#E2C9A8"), [
  ("col · LEAGUE", "colleague", "/ˈkɑːliːɡ/", "stress on 1: KAH · leeg", "a person you work with", "My *colleague* sits next to me.", "🤝", "🖥️", "point", "Stress the first part. My colleague sits next to me."),
  ("CA · rrier", "career", "/kəˈrɪr/", "stress on 2: kuh · REER", "your working life over many years", "She wants a *career* in design.", "🎨", "📈", "speak", "Stress the end. She wants a career in design."),
  ("en · TRE · preneur", "entrepreneur", "/ˌɑːntrəprəˈnɝː/", "AHN · truh · pruh · NUR", "a person who starts a business", "My uncle is an *entrepreneur*.", "🚀", "💡", "yay", "It starts with ahn. My uncle is an entrepreneur."),
  ("re · SUME (start again)", "résumé", "/ˈrezəmeɪ/", "3 parts: REZ · uh · may", "a paper about your work history", "Please send me your *résumé*.", "📄", "📬", "warn", "It ends like the month May. Please send me your résumé."),
  ("HEER · archy", "hierarchy", "/ˈhaɪərɑːrki/", "starts like HIGH: HAI · er · ar · kee", "the order of levels in a company", "Our *hierarchy* is very simple.", "🪜", "🏢", "think", "It starts like high. Our hierarchy is very simple."),
]),
"w1222_nature": _five("Weather and nature 🌨️", "You say these five nature words wrong. Can you pass the winter test?",
  "How many did you get right? Write your score. Practice every English sound on our website.", ("#E2F3FF", "#F5FBFF", "#CFD8E3"), [
  ("DROT", "drought", "/draʊt/", "silent GH: DROUT", "a long time with no rain", "The *drought* hurt the farmers.", "☀️", "🌾", "oops", "It rhymes with out. The drought hurt the farmers."),
  ("tem · per · A · ture", "temperature", "/ˈtemprətʃər/", "3 parts: TEM · pruh · cher", "how hot or cold it is", "The *temperature* is dropping tonight.", "🌡️", "🌙", "point", "Most people say three parts. The temperature is dropping tonight."),
  ("MEE · dow", "meadow", "/ˈmedoʊ/", "short E: MEH · doh", "a field of grass and flowers", "Sheep sleep in the *meadow*.", "🌼", "🐑", "yay", "The E is short. Sheep sleep in the meadow."),
  ("WOOL · fuh", "wolf", "/wʊlf/", "1 part: WOOLF", "a wild animal like a big dog", "We heard a *wolf* last night.", "🐺", "🌕", "listen", "Keep it to one part. We heard a wolf last night."),
  ("hu · RRI · cane", "hurricane", "/ˈhɝːəkeɪn/", "stress on 1: HUR · uh · kayn", "a very strong storm", "The *hurricane* is moving north.", "🌀", "🌊", "warn", "Stress the first part. The hurricane is moving north."),
]),
"w1223_tech": _five("Phone words 📱", "You use your phone daily but can you say these five words?",
  "How many did you get right? Tell me in the comments. Hear every word with real audio on our website.", ("#E9F4FF", "#F7FBFF", "#CFD8E3"), [
  ("i · MAGE (like page)", "image", "/ˈɪmɪdʒ/", "2 parts: IM · ij", "a picture", "Can you send me that *image*?", "🖼️", "📤", "point", "The end sounds like ij. Can you send me that image?"),
  ("DE · vice", "device", "/dɪˈvaɪs/", "stress on 2: dih · VAIS", "a phone, tablet or other machine", "Please charge your *device*.", "📱", "🔋", "speak", "Stress the end. Please charge your device."),
  ("MEH · meh", "meme", "/miːm/", "1 part: MEEM", "a funny picture people share", "He sent me a cat *meme*.", "🐱", "😂", "yay", "It rhymes with team. He sent me a cat meme."),
  ("mo · BILE (like smile)", "mobile", "/ˈmoʊbəl/", "US: MOH · bul (UK: MOH · bile)", "a phone you can carry", "My *mobile* data is gone.", "📶", "😱", "oops", "In American English it ends like bull. My mobile data is gone."),
  ("PRI · vacy (like sit)", "privacy", "/ˈpraɪvəsi/", "US: PRAI · vuh · see (UK also PRIV)", "keeping your information safe", "Check your *privacy* settings.", "🔒", "⚙️", "warn", "In American English it starts with pry. Check your privacy settings."),
]),
"w1224_home": _five("Cozy home words 🏠", "Five words from your own home that sound strange in English. Ready?",
  "How many did you get right? Comment your score. Practice every English sound on our website.", ("#FFE9F4", "#FFF7FB", "#E8D3BE"), [
  ("AI · ron", "iron", "/ˈaɪərn/", "say it like I · urn", "a hot tool that makes clothes flat", "Careful, the *iron* is still hot.", "👔", "🔥", "warn", "The R comes after the vowel. Careful, the iron is still hot."),
  ("va · cu · um (3 slow parts)", "vacuum", "/ˈvækjuːm/", "2 parts: VAK · yoom", "a machine that cleans the floor", "I need to *vacuum* the carpet.", "🧹", "✨", "point", "Just two parts. I need to vacuum the carpet."),
  ("fur · NI · ture", "furniture", "/ˈfɝːnɪtʃər/", "stress on 1: FUR · nih · cher", "tables, chairs and beds", "We bought new *furniture*.", "🛋️", "🪑", "yay", "Stress the first part. We bought new furniture."),
  ("SHIM · ney", "chimney", "/ˈtʃɪmni/", "CH like cheese: CHIM · nee", "the pipe that takes smoke out", "Smoke is rising from the *chimney*.", "🏡", "💨", "think", "It starts like cheese. Smoke is rising from the chimney."),
  ("ma · TRESS", "mattress", "/ˈmætrəs/", "stress on 1: MAT · rus", "the soft part of a bed", "This *mattress* is so comfortable.", "🛏️", "😴", "speak", "Stress the first part. This mattress is so comfortable."),
]),
"w1225_food": _five("Sweet and party food 🍫", "Five tasty words people say wrong at the table. How many can you say?",
  "How many did you get right? Write your score. Practice every English sound with real audio on our website.", ("#FFF4D6", "#FFFBEF", "#E8D3BE"), [
  ("CHO · co · late (3 parts)", "chocolate", "/ˈtʃɔːklət/", "2 parts: CHAWK · lut", "a sweet brown food", "Hot *chocolate* is perfect tonight.", "🍫", "☕", "yay", "Most people say two parts. Hot chocolate is perfect tonight."),
  ("GUH · notchy", "gnocchi", "/ˈnjoʊki/", "silent G: NYOH · kee", "small soft pasta made with potato", "I'll have the *gnocchi*, please.", "🍝", "🥔", "speak", "The G is silent. I'll have the gnocchi, please."),
  ("kwi · NO · a", "quinoa", "/ˈkiːnwɑː/", "2 parts: KEEN · wah", "a small healthy seed you cook", "This salad has *quinoa* in it.", "🥗", "🌱", "point", "Say keen wah. This salad has quinoa in it."),
  ("pis · TA · kee · o", "pistachio", "/pɪˈstæʃioʊ/", "SH sound: pih · STASH · ee · oh", "a small green nut", "One scoop of *pistachio*, please.", "🍨", "🥜", "think", "It has a sh sound. One scoop of pistachio, please."),
  ("ca · RA · mel", "caramel", "/ˈkærəməl/", "stress on 1: KAIR · uh · mul", "cooked sugar, soft and golden", "I love *caramel* on popcorn.", "🍮", "🍿", "yay", "Stress the first part. I love caramel on popcorn."),
]),
"w1226_money": _five("Money words 💰", "Before you talk about money, check these five words. Can you score five?",
  "How many did you get right? Comment below. Practice every English sound on our website.", ("#E6FFF4", "#F6FFFB", "#CFE7DC"), [
  ("BU · get", "budget", "/ˈbʌdʒɪt/", "2 parts: BUJ · it", "a plan for your money", "We have a small *budget*.", "📋", "🪙", "point", "The middle sounds like J. We have a small budget."),
  ("DEH · po · sit", "deposit", "/dɪˈpɑːzɪt/", "stress on 2: dih · PAH · zit", "money you pay first", "I paid a *deposit* for the room.", "🔑", "💵", "speak", "Stress the middle. I paid a deposit for the room."),
  ("fi · NANS (like fin)", "finance", "/ˈfaɪnæns/", "starts like fine: FAI · nans", "the work of managing money", "My sister works in *finance*.", "🏦", "📊", "yay", "It starts like fine. My sister works in finance."),
  ("E · co · NO · my", "economy", "/ɪˈkɑːnəmi/", "stress on CON: ih · KAH · nuh · mee", "the money system of a country", "The local *economy* is growing.", "🏭", "📈", "think", "Stress the con part. The local economy is growing."),
  ("COO · rrency", "currency", "/ˈkɝːənsi/", "like fur: KUR · un · see", "the money a country uses", "What *currency* do they use there?", "💱", "🌍", "warn", "The first part rhymes with fur. What currency do they use there?"),
]),
"w1227_party": _five("Celebration words 🥂", "Going to a party? Say these five celebration words first.",
  "How many did you get right? Tell me in the comments. Practice speaking every day on our website.", ("#FFE9F4", "#FFF7FB", "#E8D3BE"), [
  ("CHAM · pag · ne", "champagne", "/ʃæmˈpeɪn/", "silent G: sham · PAYN", "a sparkling wine for big days", "They opened a bottle of *champagne*.", "🍾", "🥂", "yay", "It starts with sh. They opened a bottle of champagne."),
  ("BOW · quet", "bouquet", "/boʊˈkeɪ/", "silent T: boh · KAY", "a bunch of flowers", "She held a lovely *bouquet*.", "💐", "🎀", "speak", "The T is silent. She held a lovely bouquet."),
  ("ANNI · VER · sa · ry (4 stresses)", "anniversary", "/ˌænɪˈvɝːsəri/", "stress on VER: an · ih · VUR · suh · ree", "the same date each year", "Happy *anniversary* to you both!", "💍", "🎂", "point", "Stress the ver part. Happy anniversary to you both!"),
  ("MIS · TLE · toe (T spoken)", "mistletoe", "/ˈmɪsəltoʊ/", "silent T: MIS · ul · toh", "a green plant hung in winter", "Look, there's *mistletoe* above you.", "🌿", "😳", "oops", "The first T is silent. Look, there's mistletoe above you."),
  ("ce · RE · mony", "ceremony", "/ˈserəmoʊni/", "stress on 1: SAIR · uh · moh · nee", "a formal special event", "The *ceremony* starts at noon.", "🎊", "🕛", "think", "Stress the first part. The ceremony starts at noon."),
]),
})
