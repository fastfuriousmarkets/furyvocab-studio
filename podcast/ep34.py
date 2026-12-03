# FuryVocab Podcast Episode 34: How to Apologize in English (small, serious, at work, accepting apologies)
from pk import part
SCENES = {
 "p34_hello": (("#FFE9F4", "#FFF7FB", "#E8D3BE"), [("🙇", 460, 80, 130), ("💐", 700, 70, 110), ("💗", 650, 230, 90)], "wave", "SAYING SORRY"),
 "p34_small": ("CAFE", [("🦶", 460, 80, 130), ("☕", 690, 100, 110), ("🙂", 640, 240, 90)], "oops", None),
 "p34_real": ("ROOM", [("💔", 460, 80, 130), ("🗣️", 690, 100, 110), ("🤲", 640, 240, 90)], "speak", "A REAL APOLOGY"),
 "p34_work": ("OFFICE", [("📧", 460, 80, 130), ("🔧", 690, 100, 110), ("📅", 640, 240, 90)], "point", None),
 "p34_accept": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("🤗", 460, 80, 130), ("👌", 690, 100, 110), ("🌱", 640, 240, 90)], "yay", "IT'S OKAY"),
 "p34_story": ("ROOM", [("🏺", 460, 80, 130), ("🦊", 690, 100, 110), ("🧩", 640, 240, 90)], "think", None),
}
PARTS = [
 part("intro", "Welcome to the FuryVocab Podcast 🎙️", "p34_hello", """
F Hi everyone, welcome to the FuryVocab podcast. I'm Fury.
L And I'm Leo. Before we start, Fury, I'm sorry.
F For what?
L I don't know yet. I just like to be early.
F That's today's problem exactly. Many learners use one word, sorry, for everything.
L Stepping on a foot, forgetting a birthday, breaking a window. Sorry, sorry, sorry.
F And they all sound the same size. Today we'll match the apology to the mistake.
L Small accidents, serious mistakes, work apologies, and how to accept one.
F When you hear your turn, pause and speak.
L Let's begin. Sorry in advance for my singing.
"""),
 part("small", "Part 1 · Small Everyday Moments ☕", "p34_small", """
F For tiny accidents, keep it short.
L I bump into someone in a café.
F Say, oh, sorry about that. Or, my bad, if it's a friend.
L My bad is casual. Don't use it with your boss after deleting a file.
F Please don't. If you need to pass someone, say excuse me.
L Excuse me comes before you do something. Sorry comes after.
F That's a very handy rule. If you didn't hear someone, say sorry, could you say that again?
L And pardon is a slightly more formal way to ask.
F If you accidentally spill a drink near someone, say, I'm so sorry, let me grab a napkin.
L Offering help is better than repeating sorry five times.
F Exactly. One sorry plus one action.
L Another one, I didn't mean to. It tells them it was an accident.
F For example, oh no, I didn't mean to take your seat.
L Your turn. You step on someone's foot. What do you say and do? |p
F Good. One sorry, and maybe check they can still walk.
"""),
 part("real", "Part 2 · When It Really Matters 💔", "p34_real", """
F Bigger mistakes need more than two words.
L Like forgetting your best friend's birthday.
F Have you done that, Leo?
L I'm not saying I have. I'm saying I'm still buying the cake.
F A strong apology has four parts. Say it, own it, show you understand, and fix it.
L Part one. I'm really sorry. Really adds weight.
F Part two. It was my fault. I should have checked the date.
L Should have is for the better choice you didn't make.
F Part three. I understand why you're upset.
L Upset means sad and a bit angry.
F Part four. Let me make it up to you.
L Make it up to you means do something good to repair the damage.
F Be careful with but. I'm sorry, but you were late too. That destroys the apology.
L But works like an eraser. Everything before it disappears.
F Also avoid, I'm sorry you feel that way. It sounds like the feeling is the problem.
L Your turn. You forgot your friend's birthday. Use all four parts. I'm really sorry. |p
F That was thoughtful. Your friend will forgive you.
"""),
 part("work", "Part 3 · Apologizing at Work 📧", "p34_work", """
F At work, be calm and practical.
L No crying into the printer.
F Start with, I apologize for the confusion. Apologize is a bit more formal than sorry.
L Confusion means people didn't understand what was happening.
F Then, that was an oversight on my part.
L An oversight is a mistake because you missed something. It sounds very professional.
F On my part means it came from me.
L Then the fix. I've already corrected the file, and I've sent the new version.
F And the future. I'll double check the numbers from now on.
L Double check means check twice.
F For a late reply, write, thank you for your patience.
L That one is clever. It's positive instead of heavy.
F One apology is enough at work. Then talk about the solution.
L Your turn. You sent the wrong file to your team. What do you write? |p
F Great. Short, honest and already fixed.
"""),
 part("accept", "Part 4 · Accepting an Apology 🤗", "p34_accept", """
F Now someone says sorry to you.
L I usually freeze and say, thank you very much, like I won a prize.
F Try, no worries. It means it's not a problem.
L Don't worry about it. That's friendly.
F It happens. This one is kind, because it says everyone makes mistakes.
L For something bigger, you can say, I appreciate you saying that.
F Appreciate means you're grateful for it.
L And if you're still a little hurt?
F Be honest and gentle. Thanks for apologizing. I just need a bit of time.
L That's allowed?
F Of course. Accepting doesn't have to be instant.
L If the thing is already over, let's just move on.
F Move on means stop thinking about it and continue.
L Your turn. A friend says, sorry I was so grumpy yesterday. Answer kindly. |p
F Lovely answer. That's how friendships stay warm.
"""),
 part("story", "Part 5 · Story Practice 🏺", "p34_story", """
L Fury, it's time for a confession. I broke your flower vase.
F My favorite one?
L Is there any chance it was your least favorite?
F There is no chance.
L Okay. Fury, I'm really sorry. It was my fault. I was juggling oranges next to it.
F Juggling oranges. Indoors.
L I should have gone outside. I understand why you're upset. Let me make it up to you. I'll buy a new one this weekend.
F I appreciate you saying that. And thank you for telling me yourself.
L So we can move on?
F We can move on. The oranges, however, are staying in the kitchen.
L Listeners, did you hear the four parts? Say it, own it, understand, fix it.
F Now you try. You broke something small that belongs to a roommate. Apologize with the four parts. |p
L Beautiful. No oranges were harmed in your version.
"""),
 part("practice", "Practice · The Late Friend ⏰", "p34_accept", """
F One more full conversation. Leo is very late to meet me for a film. Listen.
L Fury, I'm so sorry. Have you been waiting long?
F Forty minutes. The film already started.
L That's completely my fault. I should have left earlier.
F I tried calling you twice.
L My phone was in my other jacket. I understand why you're upset.
F I was a little worried, to be honest.
L I'm sorry for worrying you. I didn't mean to. Let me make it up to you.
F How exactly?
L The next film is at eight. The tickets are on me, and so is dinner.
F Dinner too? That's a strong apology.
L And from now on, I'll message you if I'm running behind.
F I appreciate that. Okay, no worries. Let's move on.
L Thank you for being so understanding.
F Did you hear it? Fault, understanding, repair and a promise for the future.
L Your turn. You're the late one. Apologize to your friend. |p
F Your friend says, I tried calling you twice. Respond without making excuses. |p
L Now offer a way to make it up. |p
F And now switch. Accept your friend's apology kindly. |p
L Lovely. Friendship saved, and dinner ordered.
"""),
 part("recap", "Review & Quiz 📝", "p34_hello", """
F Quiz time. Answer before Leo does.
F What do you say before you pass someone? |p
L Excuse me.
F What's a formal word for a mistake where you missed something? |p
L An oversight.
F Which little word can destroy an apology? |p
L But.
F What phrase means do something good to repair the damage? |p
L Make it up to you.
F And what does move on mean? |p
L Stop thinking about it and continue.
F Great work. Today's challenge, replace one plain sorry with a better sentence.
L Practice speaking with shadowing at english dot fast furious markets dot com.
F Thanks for listening. See you next time.
L And sorry for the episode being so good. Bye!
"""),
]
VOCAB = [
 ("my bad", "p34_small", "/maɪ bæd/", "casual: my mistake"),
 ("didn't mean to", "p34_small", "/ˈdɪdənt miːn tuː/", "it was an accident"),
 ("my fault", "p34_real", "/maɪ fɔːlt/", "I caused it"),
 ("should have", "p34_real", "/ˈʃʊd əv/", "the better choice you missed"),
 ("upset", "p34_real", "/ʌpˈset/", "sad and a bit angry"),
 ("make it up to you", "p34_real", "/meɪk ɪt ʌp tə juː/", "repair the damage kindly"),
 ("oversight", "p34_work", "/ˈoʊvɚsaɪt/", "a mistake from missing something"),
 ("double check", "p34_work", "/ˈdʌbəl tʃek/", "check twice"),
 ("no worries", "p34_accept", "/noʊ ˈwɝːiz/", "it's not a problem"),
 ("appreciate", "p34_accept", "/əˈpriːʃieɪt/", "be grateful for"),
 ("move on", "p34_accept", "/muːv ɑːn/", "continue and let it go"),
]
