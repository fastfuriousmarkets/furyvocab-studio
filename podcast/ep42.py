# FuryVocab Podcast Episode 42: Talk About Sleep and Rest in English
from pk import part
SCENES = {
 "p42_hello": (("#2B3A67", "#45578F", "#3A4570"), [("🌙", 460, 80, 130), ("🛏️", 700, 80, 120), ("⭐", 640, 240, 80)], "wave", "SLEEP TALK"),
 "p42_bed": (("#2B3A67", "#45578F", "#3A4570"), [("🪥", 460, 80, 130), ("📖", 690, 100, 110), ("📵", 640, 240, 90)], "point", "BEDTIME"),
 "p42_night": (("#2B3A67", "#45578F", "#3A4570"), [("👀", 460, 80, 130), ("🐑", 690, 100, 110), ("💭", 640, 240, 90)], "think", "AT NIGHT"),
 "p42_morn": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("⏰", 460, 80, 130), ("☀️", 690, 100, 110), ("🥱", 640, 240, 90)], "oops", "MORNING"),
 "p42_rest": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("🌳", 460, 80, 130), ("🛀", 690, 100, 110), ("🧘", 640, 240, 90)], "yay", None),
 "p42_tips": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("💡", 460, 80, 130), ("📝", 690, 100, 110), ("😌", 640, 240, 90)], "speak", "ADVICE"),
}
PARTS = [
 part("intro", "Welcome to the FuryVocab Podcast 🎙️", "p42_hello", """
F Hi everyone, welcome to the FuryVocab podcast. I'm Fury.
L And I'm Leo. I'm here in body only.
F Late night?
L I watched one video. Then it was four in the morning.
F Today we talk about sleep and rest. Bedtime, bad nights, mornings, relaxing and advice.
L This is conversation practice, not medical advice. For real sleep problems, see a doctor.
F When you hear your turn, pause and speak.
L Softly. I'm napping.
"""),
 part("bed", "Part 1 · Going to Bed 🪥", "p42_bed", """
F Start with your routine. I usually go to bed around eleven.
L Go to bed means get into bed. Go to sleep means begin sleeping.
F I go to bed at eleven, but I don't fall asleep until midnight.
L Fall asleep is the moment you stop being awake.
F Before bed, I brush my teeth and read a few pages.
L I set my alarm.
F Set an alarm means choose the time it rings.
L And I put my phone on charge, far away from me.
F To stay up means not go to bed. I stayed up late last night.
L An early night means going to bed sooner than normal. I need an early night.
F We also say, I'm going to turn in.
L Turn in means go to bed. It's casual.
F Your turn. When do you go to bed? I usually. |p
L Better than me. Much better.
"""),
 part("night", "Part 2 · A Bad Night 👀", "p42_night", """
F When sleep doesn't come, say, I couldn't get to sleep.
L Or, I was tossing and turning all night.
F Toss and turn means move around and not rest.
L I kept waking up.
F Keep plus ing shows something happens again and again.
L If you sleep very well, you can say, I slept like a log.
F A log is a big piece of wood. It never moves.
L Or, I was out like a light.
F That means you fell asleep very quickly.
L I'm a light sleeper means small noises wake you.
F A heavy sleeper can sleep through anything.
L I'm a heavy sleeper. I slept through a fire alarm test.
F Do you have dreams?
L We say, I had a strange dream. I had, not I saw.
F Very useful. And a nightmare is a frightening dream.
F Your turn. How did you sleep last night? Last night I. |p
L Thank you for your honest report.
"""),
 part("morn", "Part 3 · The Morning 🥱", "p42_morn", """
F Morning has its own phrases.
L I woke up at seven, but I got up at eight.
F Wake up means open your eyes. Get up means leave the bed.
L The hour between them is very important to me.
F I pressed snooze three times.
L Snooze is the button that lets you sleep a few more minutes.
F If you didn't wake up in time, say, I overslept.
L Overslept is the past of oversleep.
F How do you feel? I feel refreshed.
L Refreshed means full of energy after rest.
F Or the opposite, I feel groggy.
L Groggy means slow and confused after sleep.
F Are you a morning person?
L I'm a night owl. A night owl likes to stay up.
F And an early bird loves mornings.
F Your turn. Are you an early bird or a night owl? I'm. |p
L Welcome to the club, whichever it is.
"""),
 part("rest", "Part 4 · Rest and Relaxing 🛀", "p42_rest", """
F Rest is more than sleep.
L To take a break means stop for a short time.
F I took a nap after lunch.
L A nap is a short sleep in the day. We say take a nap.
F To unwind, I take a long bath.
L Unwind means relax after stress.
F I like to put my feet up with a cup of tea.
L Put your feet up means sit and do nothing.
F A walk helps me clear my head.
L Clear your head means stop worrying and think calmly.
F On weekends, some people have a lie in.
L A lie in means staying in bed later in the morning. That's British. Americans say sleep in.
F And when you're very tired, I'm worn out.
L Or, I'm running on empty.
F Your turn. How do you unwind? To unwind, I. |p
L That sounds peaceful. I'm copying it.
"""),
 part("tips", "Part 5 · Giving Gentle Advice 💡", "p42_tips", """
F When a friend is tired, give gentle advice.
L Start soft. Have you tried going to bed a bit earlier?
F Have you tried plus ing is a kind suggestion.
L Or, it might help to put your phone away.
F You could try reading instead.
L If I were you, I'd skip the late coffee.
F If I were you is for advice. Were, not was.
L And if it goes on for a long time, you could say, maybe talk to a doctor about it.
F Good friends listen first. That sounds exhausting.
L Exhausting means it makes you very tired.
F Then ask, is something keeping you up?
L Keep you up means stop you from sleeping.
F Your turn. Leo can't sleep. Give him one idea. Have you tried. |p
L I'll try it tonight. Probably. Maybe.
"""),
 part("fix", "Quick Fixes 🔧", "p42_tips", """
F Before we practice, three sleepy mistakes.
L I slept at eleven and woke at seven.
F If you mean the time you got into bed, say, I went to bed at eleven.
L Next. I didn't sleep enough yesterday night.
F We say last night.
L Next. I'm used to sleep late.
F Say, I'm used to sleeping late.
L Because to here is followed by the ing form.
F And I used to sleep late means you did it before, but not now.
L Small difference, big meaning.
F Your turn. Say one habit you're used to. I'm used to. |p
L Very well said. Now go and rest.
"""),
 part("practice", "Practice · A Sleepy Chat ☕", "p42_morn", """
F Listen to the whole chat. Leo arrives yawning.
L Morning. Sorry, I'm a bit groggy.
F Rough night?
L I couldn't get to sleep. I was tossing and turning.
F Is something keeping you up?
L Mostly my own videos.
F Have you tried leaving your phone in another room?
L Not yet. My alarm is on it.
F You could use a small alarm clock.
L That's actually a good idea. Did you sleep well?
F Like a log. I had an early night.
L I'm jealous. I might take a nap at lunch.
F Your turn. Say how you slept. |p
L Give a friend one gentle idea. |p
F And say what you'll do tonight. |p
L Great. Everyone here deserves a rest.
"""),
 part("recap", "Review and Quiz 📝", "p42_hello", """
F Quiz time. Answer before Leo does.
F What means sleep longer than you planned? |p
L Oversleep.
F What is a short sleep in the day? |p
L A nap.
F What do you call a person who likes to stay up late? |p
L A night owl.
F What means relax after stress? |p
L Unwind.
F And how do you say you slept very well? |p
L I slept like a log.
F Great job. Tonight, tell yourself your routine in English.
L Keep practicing at english dot fast furious markets dot com.
F Thanks for listening, and see you next time.
L Good night. It's two in the afternoon, but good night.
"""),
]
VOCAB = [
 ("fall asleep", "p42_bed", "/fɔːl əˈsliːp/", "start sleeping"),
 ("stay up", "p42_bed", "/steɪ ʌp/", "not go to bed"),
 ("tossing and turning", "p42_night", "/ˈtɔːsɪŋ ən ˈtɜːrnɪŋ/", "moving and not resting"),
 ("light sleeper", "p42_night", "/laɪt ˈsliːpər/", "noises wake you"),
 ("overslept", "p42_morn", "/ˌoʊvərˈslept/", "slept too long"),
 ("groggy", "p42_morn", "/ˈɡrɑːɡi/", "slow after sleep"),
 ("night owl", "p42_morn", "/naɪt aʊl/", "likes late nights"),
 ("unwind", "p42_rest", "/ʌnˈwaɪnd/", "relax after stress"),
 ("nap", "p42_rest", "/næp/", "short day sleep"),
]
