# FuryVocab Weekend Special: Career English 2, talk about your job in 6 new professions (electrician, pilot, farmer, firefighter, librarian, delivery driver)
from pk import part
SCENES = {
 "p65_intro": (("#E8F3FF", "#F7FBFF", "#D3DEEA"), [("💼", 450, 70, 140), ("⚡", 690, 80, 110), ("🌾", 640, 250, 80)], "wave", "CAREER ENGLISH 2"),
 "p65_elec": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("⚡", 460, 80, 130), ("🔌", 690, 100, 110), ("🪜", 640, 250, 80)], "point", "JOB 1 · ELECTRICIAN"),
 "p65_pilot": (("#E2F3FF", "#F5FBFF", "#CFD8E3"), [("✈️", 460, 80, 130), ("☁️", 690, 100, 110), ("🧭", 640, 250, 80)], "speak", "JOB 2 · PILOT"),
 "p65_farm": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("🌾", 460, 80, 130), ("🚜", 690, 100, 110), ("🐄", 640, 250, 80)], "yay", "JOB 3 · FARMER"),
 "p65_fire": (("#FFE9E4", "#FFF6F3", "#E2B8A8"), [("🚒", 460, 80, 130), ("🔥", 690, 100, 110), ("🧑‍🚒", 640, 250, 80)], "warn", "JOB 4 · FIREFIGHTER"),
 "p65_lib": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("📚", 460, 80, 130), ("🔎", 690, 100, 110), ("🤫", 640, 250, 80)], "think", "JOB 5 · LIBRARIAN"),
 "p65_drive": (("#FFEBDD", "#FFF7F1", "#E2C2A2"), [("📦", 460, 80, 130), ("🚐", 690, 100, 110), ("📍", 640, 250, 80)], "wave", "JOB 6 · DELIVERY"),
 "p65_you": (("#E8F3FF", "#F7FBFF", "#D3DEEA"), [("🎤", 460, 80, 130), ("⭐", 690, 100, 100)], "speak", "YOUR JOB"),
}
PARTS = [
 part("intro", "Career English 2: Talk About Your Job 💼", "p65_intro", """
F Hi everyone, welcome to a weekend special on FuryVocab. I'm Fury.
L And I'm Leo. Today is Career English, part two. Six brand new jobs.
F An electrician, a pilot, a farmer, a firefighter, a librarian and a delivery driver.
L For each job, you hear how a person answers, what do you do?
F Then a short moment from their day, with the key phrases.
L Then you play the role. Speak out loud in the pause.
F Even if your job is not on the list, listen to all six. Many phrases work in any job.
L At the end you build your own answer.
F Let's clock in!
"""),
 part("elec", "Job 1 · The Electrician ⚡", "p65_elec", """
F Job one. The electrician. Electricians work with wires, power and safety.
L Here is how an electrician might answer.
F I'm an electrician. I install lights and sockets in homes, and I fix electrical problems.
L Install means put something in place so it works.
F A socket is the hole in the wall where you plug something in.
L Now a moment at work. A customer calls.
F Hello, the power is out in my kitchen.
L Don't worry. Have you checked the fuse box?
F A fuse box is a box that protects the electricity in a home.
L Yes, but I'm not sure what to look for.
F I'll come this afternoon and take a look. Please don't touch anything.
L Thank you. I'll wait.
F Three key phrases. I'll take a look. A simple promise to check a problem.
L Second, the power is out. It means there is no electricity.
F Third, don't touch anything. A safety order. Short and clear.
F Your turn. You are the electrician. Say what you do. I'm an electrician. |p
L I install lights and sockets, and I fix electrical problems.
F Now tell a customer you will come this afternoon. I'll come this afternoon and. |p
L I'll come this afternoon and take a look. Please don't touch anything.
F Job one, done. Calm voice, safe advice.
"""),
 part("pilot", "Job 2 · The Pilot ✈️", "p65_pilot", """
F Job two. The pilot. Pilots speak in short, clear sentences.
L Here is how a pilot answers.
F I'm a pilot for a regional airline. I fly short routes, and I work with a small crew.
L A crew is a group of people who work together on a plane or ship.
F A route is the path from one place to another.
L Now a message to the passengers.
F Good afternoon, ladies and gentlemen. This is your captain speaking.
L Captain means the pilot in charge.
F We're flying at thirty thousand feet, and the weather ahead looks smooth.
L Smooth means without bumps.
F We may hit some turbulence in about ten minutes.
L Turbulence is shaking of the plane in the air.
F Please keep your seat belts fastened. Thank you.
L Three key phrases. This is your captain speaking. The classic opening.
F Second, we may hit some turbulence. May shows it is possible, not sure.
L Third, please keep your seat belts fastened. Please makes an order polite.
F Your turn. You are the captain. Begin the message. Good afternoon. This is. |p
L Good afternoon, ladies and gentlemen. This is your captain speaking.
F Now warn about turbulence. We may hit some. |p
L We may hit some turbulence. Please keep your seat belts fastened.
F Job two, done. Slow voice, clear words.
"""),
 part("farm", "Job 3 · The Farmer 🌾", "p65_farm", """
F Job three. The farmer. Farmers talk about seasons, animals and weather.
L Here is how a farmer answers.
F I'm a farmer. I grow rice and vegetables, and I keep a few cows.
L Grow means plant and take care of until ready.
F I get up at five every morning to feed the animals.
L To feed means to give food.
F Now a chat at the market.
L How was the harvest this year?
F Harvest means collecting the crops when they are ready.
F Pretty good, thanks. We had plenty of rain, so the crops did well.
L Crops are plants that farmers grow.
F But the price of fuel is high, so it's been a tough year.
L Tough means difficult.
F Three key phrases. I grow. Short and strong for what you produce.
L Second, did well. It means grew well or went well.
F Third, a tough year. A natural way to describe a hard time.
F Your turn. You are the farmer. Say what you grow. I grow. |p
L I grow rice and vegetables, and I keep a few cows.
F Now describe your year. It's been a. |p
L It's been a good year. We had plenty of rain.
F Job three, done. Fresh air and honest words.
"""),
 part("fire", "Job 4 · The Firefighter 🚒", "p65_fire", """
F Job four. The firefighter. This job is about speed and trust.
L Here is how a firefighter answers.
F I'm a firefighter. I put out fires, and I help people in emergencies.
L Put out means stop a fire.
F An emergency is a sudden dangerous situation.
L Now a moment at the scene.
F Is everyone out of the building?
L I think so. But my neighbor might still be upstairs.
F Stay calm. Which floor is she on?
L The second floor.
F Okay. Please move back behind the line. We'll go in and check.
L Thank you so much.
F Three key phrases. Stay calm. It helps in any stressful moment.
L Second, move back. It means go away from something dangerous.
F Third, we'll go in and check. A clear plan in one short sentence.
F Your turn. You are the firefighter. Say what you do. I'm a firefighter. |p
L I put out fires, and I help people in emergencies.
F Now calm a worried person. Stay calm. |p
L Stay calm. Please move back. We'll go in and check.
F Job four, done. Steady voice, short sentences.
"""),
 part("lib", "Job 5 · The Librarian 📚", "p65_lib", """
F Job five. The librarian. Librarians help people find the right information.
L Here is how a librarian answers.
F I'm a librarian at a university. I help students find books and use the research database.
L A database is a big organized collection of information on a computer.
F I also run a reading club for children.
L Run means organize and lead.
F Now a moment at the desk.
L Excuse me, I'm looking for books about space.
F Of course. They're in the science section, on the second shelf.
L A shelf is a flat board for books.
F Can I borrow three books at a time?
L Yes. You can keep them for two weeks, and you can renew them online.
F Renew means extend the time.
L Three key phrases. They're in the section. Section means a part of a library.
F Second, borrow. To take something and return it later.
L Third, you can renew them online. Useful for deadlines of any kind.
F Your turn. You are the librarian. Say what you do. I'm a librarian. |p
L I help students find books and use the research database.
F Now tell a visitor where the books are. They're in the. |p
L They're in the science section, on the second shelf.
F Job five, done. A quiet voice, a helpful smile.
"""),
 part("drive", "Job 6 · The Delivery Driver 📦", "p65_drive", """
F Job six. The delivery driver. This job has addresses, time and smiles.
L Here is how a driver answers.
F I'm a delivery driver for an online store. I drop off about eighty packages a day.
L Drop off means leave something at a place.
F A package is a box you send or receive.
L Now a moment at the door.
F Hello. I have a package for Mr. Garcia.
L That's me. Thanks.
F Could you sign here, please?
L Sign means write your name.
F I'm sorry, I couldn't find your building number. The street was tricky.
L Tricky means difficult.
F No problem. Have a nice day.
L Three key phrases. I have a package for. The first sentence at the door.
F Second, could you sign here, please? A polite request with could.
L Third, have a nice day. A friendly goodbye for any job.
F Your turn. You are the driver. Say what you do. I'm a delivery driver. |p
L I drop off about eighty packages a day.
F Now ask for a signature. Could you sign. |p
L Could you sign here, please? Have a nice day.
F Job six, done. Quick, kind and on time.
"""),
 part("you", "Your Job 🎤", "p65_you", """
F Now it's your turn. Build your own answer to, what do you do?
L Use three steps. Say who you are, say where you work, say what you do.
F For example. I'm a graphic designer. I work for a small studio. I make posters and logos.
L If you are a student. I'm a student. I study history. I'm in my second year.
F Part one. Say who you are. I'm a, plus your job. |p
L Part two. Say where you work. I work for, or I work at. |p
F Part three. Say what you do. Use a verb. I build, I teach, I help. |p
L Now put it together. Say all three sentences. |p
F Great. Now a small extra. Say one thing you like about your job. What I like most is. |p
L And one thing that is tough. The hardest part is. |p
F You sound like a professional.
"""),
 part("recap", "Wrap Up and Quiz 📝", "p65_intro", """
F Quick check. What is a group who works together on a plane? |p
L A crew.
F What is the hole in the wall for plugs? |p
L A socket.
F What means shaking of a plane? |p
L Turbulence.
F What means collecting crops when they are ready? |p
L Harvest.
F What means extend the time to borrow a book? |p
L Renew.
F Great work. Say your own job answer to a friend today.
L Career English packs for many more jobs are at english dot fast furious markets dot com.
F Thanks for listening. Bye!
L Bye! I'll deliver a snack to myself.
"""),
]
VOCAB = [
 ("install", "p65_elec", "/ɪnˈstɔːl/", "put in place"),
 ("socket", "p65_elec", "/ˈsɑːkɪt/", "hole for a plug"),
 ("crew", "p65_pilot", "/kruː/", "team on a plane"),
 ("turbulence", "p65_pilot", "/ˈtɜːrbjələns/", "shaking in the air"),
 ("harvest", "p65_farm", "/ˈhɑːrvɪst/", "collecting crops"),
 ("put out", "p65_fire", "/pʊt aʊt/", "stop a fire"),
 ("emergency", "p65_fire", "/ɪˈmɜːrdʒənsi/", "sudden danger"),
 ("renew", "p65_lib", "/rɪˈnuː/", "extend the time"),
 ("drop off", "p65_drive", "/drɑːp ɔːf/", "leave at a place"),
 ("package", "p65_drive", "/ˈpækɪdʒ/", "a box you send"),
]
