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
