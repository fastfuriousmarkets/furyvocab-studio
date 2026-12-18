# FuryVocab Weekend Special: Guess the Job, an English vocabulary quiz game about jobs (three clues, guess out loud)
from pk import part
SCENES = {
 "q78_intro": (("#FFF0F6", "#FFF8FB", "#E8D3BE"), [("🎮", 450, 70, 140), ("❓", 690, 80, 120), ("💼", 640, 250, 80)], "wave", "GUESS THE JOB"),
 "q78_rules": (("#E8F1FF", "#F7FAFF", "#CFD8E3"), [("📜", 460, 80, 130), ("⏸️", 690, 100, 110), ("🏆", 640, 250, 80)], "point", "HOW TO PLAY"),
 "q78_r1": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("👩‍⚕️", 460, 80, 130), ("👨‍🍳", 690, 100, 110), ("👮", 640, 250, 80)], "think", "ROUND 1 · EVERYDAY JOBS"),
 "q78_r2": (("#FFEBDD", "#FFF7F1", "#E2C2A2"), [("🧑‍💻", 460, 80, 130), ("📊", 690, 100, 110), ("🧑‍💼", 640, 250, 80)], "speak", "ROUND 2 · OFFICE JOBS"),
 "q78_r3": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("🛠️", 460, 80, 130), ("🔧", 690, 100, 110), ("🧰", 640, 250, 80)], "point", "ROUND 3 · WHAT DO THEY USE?"),
 "q78_final": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("⚡", 460, 80, 130), ("⏱️", 690, 100, 110), ("🔥", 640, 250, 80)], "warn", "FAST ROUND"),
 "q78_end": (("#FFF0F6", "#FFF8FB", "#E8D3BE"), [("🏆", 470, 60, 140), ("🎉", 690, 90, 110), ("⭐", 640, 250, 80)], "yay", "WELL PLAYED"),
}
PARTS = [
 part("intro", "Welcome to Guess the Job 🎮", "q78_intro", """
F Hi everyone, welcome to a weekend special on FuryVocab. I'm Fury, and today we play a game.
L And I'm Leo. I've had many jobs. Mostly in my dreams.
F It's called Guess the Job. We describe a job in English, and you guess it out loud.
L It's listening practice, because you understand descriptions, not just single words.
F And speaking practice, because you say the answer before we do.
L Get a pen, or count on your fingers. Twenty questions. Fifteen points makes you a job English champion.
F Let's hear the rules.
"""),
 part("rules", "How to Play 📜", "q78_rules", """
F In rounds one and two, you hear three clues. Then a short pause.
L In the pause, say your answer out loud. Then we tell you. One point for each right answer.
F If you guess after clue one, take an extra point.
L Round three is about the tools people use at work.
F And round four is the fast round. Quick questions, quick answers.
L One tip. Listen for where they work, what they do and who they help.
F Those words help you describe any job in real life. Round one!
"""),
 part("r1", "Round 1 · Everyday Jobs 👩‍⚕️", "q78_r1", """
F Question one. This person works in a hospital.
L They help doctors and look after patients.
F They often work at night. Who are they? |p
L A nurse. A nurse looks after sick people.
F Question two. This person works in a kitchen.
L They cook food in a restaurant.
F They wear a tall white hat. Who are they? |p
L A chef. Chef starts with a sh sound. Shef.
F Question three. This person brings your letters and parcels.
L They walk or drive from house to house.
F Dogs don't always love them. Who are they? |p
L A mail carrier, or in British English, a postman.
F Question four. This person cuts and styles hair.
L You sit in a big chair and they use scissors.
F You can ask for a trim. Who are they? |p
L A hairdresser. A trim means cut just a little.
F Question five. This person keeps people safe.
L They wear a uniform and help after an accident.
F They can stop cars on the road. Who are they? |p
L A police officer.
"""),
 part("r2", "Round 2 · Office Jobs 🧑‍💻", "q78_r2", """
F Round two. Jobs you find in an office.
L Question six. This person writes code.
F They build apps and websites.
L They fix bugs. A bug is a problem in the code. Who are they? |p
F A software developer, or a programmer.
L Question seven. This person works with money and numbers.
F They check what a company spends and earns.
L Tax time is their busy season. Who are they? |p
F An accountant. Stress the second part, uh COUN tunt.
L Question eight. This person finds new workers for a company.
F They read resumes and plan interviews.
L They work in H R, human resources. Who are they? |p
F A recruiter. Recruit means find new people to join.
L Question nine. This person sits at the front desk.
F They answer the phone and welcome visitors.
L They say, how can I help you? Who are they? |p
F A receptionist.
L Question ten. This person leads a team.
F They plan the work and help people do it well.
L Everybody asks them for a day off. Who are they? |p
F A manager.
"""),
 part("r3", "Round 3 · What Do They Use? 🛠️", "q78_r3", """
F Round three. We name a tool. You say the job.
L Question eleven. A stethoscope. You put it on your chest to listen to your heart. |p
F A doctor uses a stethoscope.
L Question twelve. A hammer, nails and wood. |p
F A carpenter. A carpenter makes things from wood.
L Question thirteen. A whistle and a ball, on a football field. |p
F A referee. A referee makes sure players follow the rules.
L Question fourteen. A wrench and pipes under your sink. |p
F A plumber. The B is silent. Plum er.
L Question fifteen. A camera and lights at a wedding. |p
F A photographer. Stress the second part, fuh TOG ruh fer.
"""),
 part("final", "Fast Round ⚡", "q78_final", """
F Fast round. Five questions. Answer fast.
L Who flies a plane? |p
F A pilot.
L Who teaches children at school? |p
F A teacher.
L Who fixes cars? |p
F A mechanic.
L Who looks after your teeth? |p
F A dentist.
L Who designs buildings? |p
F An architect. The ch sounds like k. AR ki tekt.
"""),
 part("end", "Your Score 🏆", "q78_end", """
F Count your points. Twenty questions, plus extra points.
L Fifteen or more? You're a job English champion.
F Ten to fourteen? Great job. Play again next week.
L Less than ten? That's okay. Now you know twenty jobs in English.
F Your challenge. Describe your own job in three clues, like we did.
L Write them in the comments, and we try to guess.
F Career English packs for many jobs are at english dot fast furious markets dot com.
L Thanks for playing. My dream job? Professional game show host.
F See you next time!
"""),
]
VOCAB = [
 ("nurse", "q78_r1", "/nɜːrs/", "looks after patients"),
 ("chef", "q78_r1", "/ʃef/", "cooks in a restaurant"),
 ("accountant", "q78_r2", "/əˈkaʊntənt/", "works with money"),
 ("recruiter", "q78_r2", "/rɪˈkruːtər/", "finds new workers"),
 ("receptionist", "q78_r2", "/rɪˈsepʃənɪst/", "works at the front desk"),
 ("plumber", "q78_r3", "/ˈplʌmər/", "fixes pipes"),
 ("photographer", "q78_r3", "/fəˈtɑːɡrəfər/", "takes photos"),
 ("architect", "q78_final", "/ˈɑːrkɪtekt/", "designs buildings"),
]
