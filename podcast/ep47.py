# FuryVocab Podcast Episode 47: Customer Service English at Work
from pk import part
SCENES = {
 "p47_hello": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("🎧", 460, 80, 130), ("💬", 690, 90, 110), ("🙂", 640, 240, 90)], "wave", "AT YOUR SERVICE"),
 "p47_greet": (("#E2F3FF", "#F5FBFF", "#CFD8E3"), [("👋", 460, 80, 130), ("🛎️", 690, 100, 110), ("🙂", 640, 240, 90)], "speak", "GREETING"),
 "p47_ask": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("❓", 460, 80, 130), ("📝", 690, 100, 110), ("👂", 640, 240, 90)], "think", "LISTENING"),
 "p47_upset": (("#FFEBDD", "#FFF7F1", "#E2C2A2"), [("😠", 460, 80, 130), ("📦", 690, 100, 110), ("🤲", 640, 240, 90)], "oops", "COMPLAINTS"),
 "p47_solve": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("✅", 460, 80, 130), ("🔧", 690, 100, 110), ("🎉", 640, 240, 90)], "yay", "SOLUTIONS"),
}
PARTS = [
 part("intro", "Welcome to the FuryVocab Podcast 🎙️", "p47_hello", """
F Hi everyone, welcome to the FuryVocab podcast. I'm Fury.
L And I'm Leo. I once helped a customer for twenty minutes.
F That's kind.
L He was looking for the exit.
F Today is work English for helping customers.
L In a shop, on the phone, in a hotel or an office.
F You'll greet, listen, handle a complaint, and offer a solution.
L When you hear your turn, pause and speak.
F Smile on. Let's start.
"""),
 part("greet", "Part 1 · Greeting a Customer 👋", "p47_greet", """
F A warm first sentence matters.
L Good morning. How can I help you?
F Or, what can I do for you today?
L In a shop, let me know if you need anything.
F That gives the customer space.
L On the phone, thank you for calling. This is Leo speaking.
F If you're busy, I'll be with you in just a moment.
L In just a moment means very soon.
F When you come back, say, thanks for waiting.
L Thanks for waiting sounds better than sorry, sorry, sorry.
F Your turn. Answer the work phone with your name. Thank you for calling. |p
L Very professional. The phone is impressed.
"""),
 part("ask", "Part 2 · Listening and Asking 👂", "p47_ask", """
F Next, find out what they need.
L Could you tell me a bit more about the problem?
F When did it start?
L May I have your order number, please?
F May I is very polite.
L Could you spell your last name for me?
F Spell means say the letters one by one.
L Let me check that for you.
F That tells the customer you're working on it.
L Then confirm. So, the blue one arrived, but you ordered the green one. Is that right?
F Repeating it avoids mistakes.
L If you didn't hear well, sorry, the line is a bit unclear. Could you say that again?
F The line means the phone connection.
L Your turn. Ask for the order number. May I have. |p
F Clear and polite.
"""),
 part("upset", "Part 3 · Handling a Complaint 😠", "p47_upset", """
F A complaint is when someone says they're not happy.
L First, stay calm and don't argue.
F I'm really sorry to hear that.
L I understand how frustrating that must be.
F Frustrating means it makes you feel stuck and annoyed.
L Thank you for letting us know.
F Never say, that's not my problem.
L Say, let me see what I can do.
F If it's your company's mistake, we apologize for the mistake.
L If you need help from a manager, let me get my supervisor for you.
F A supervisor is the person in charge of a team.
L If they're shouting, speak slowly and softly.
F Your turn. Show you understand an upset customer. I understand how. |p
L Lovely. The temperature just went down.
"""),
 part("solve", "Part 4 · Offering a Solution ✅", "p47_solve", """
F Now fix it.
L We can send you a replacement.
F A replacement is a new one instead of the broken one.
L Or, we can offer you a refund.
F A refund is your money back.
L Which would you prefer?
F Giving a choice makes people feel better.
L It should arrive within three days.
F Within means before the end of that time.
L I'll send you an email to confirm.
F Then check, is there anything else I can help you with?
L And close warmly. Thank you for your patience.
F Patience means waiting without getting angry.
L Your turn. Offer two choices. We can send. |p
F Great. A happy customer is coming.
"""),
 part("fix", "Quick Fixes 🔧", "p47_ask", """
F Let's fix some service mistakes.
L Number one. What do you want?
F Say, how can I help you?
L Number two. Wait.
F Say, could you hold for a moment, please?
L Hold means stay on the phone.
F Number three. You're wrong.
L Say, I think there may be a misunderstanding.
F A misunderstanding is when two people understand different things.
L Your turn. Ask someone to hold on the phone. Could you. |p
F Smooth.
"""),
 part("practice", "Practice · A Full Call 🎧", "p47_greet", """
F Now a full call. I'm the worker. Leo is the customer.
F Thank you for calling. This is Fury. How can I help you?
L My new lamp arrived broken.
F I'm really sorry to hear that. May I have your order number?
L It's five two eight.
F Let me check that for you. Yes, I see it.
L Can you send another one?
F Of course. We can send a replacement or offer a refund.
L A replacement, please.
F It should arrive within three days. Anything else?
F Your turn. You're the worker. Greet the customer. |p
L Say you're sorry about the problem. |p
F Offer a solution. |p
L Five stars from me.
"""),
 part("recap", "Review and Quiz 📝", "p47_hello", """
F Quiz time. Answer before Leo does.
F What's money back called? |p
L A refund.
F What's a new item instead of a broken one? |p
L A replacement.
F What's a polite way to say wait on the phone? |p
L Could you hold for a moment?
F Who is in charge of a team? |p
L A supervisor.
F What do you say after a long wait? |p
L Thank you for your patience.
F Excellent. Your challenge is to practice the greeting five times today.
L Career English packs are at english dot fast furious markets dot com.
F Thanks for listening, and see you next time.
L Bye! The exit is on your left.
"""),
]
VOCAB = [
 ("order number", "p47_ask", "/ˈɔːrdər ˈnʌmbər/", "the code of your order"),
 ("line", "p47_ask", "/laɪn/", "phone connection"),
 ("complaint", "p47_upset", "/kəmˈpleɪnt/", "saying you're not happy"),
 ("frustrating", "p47_upset", "/ˈfrʌstreɪtɪŋ/", "annoying"),
 ("supervisor", "p47_upset", "/ˈsuːpərvaɪzər/", "person in charge"),
 ("replacement", "p47_solve", "/rɪˈpleɪsmənt/", "a new one instead"),
 ("refund", "p47_solve", "/ˈriːfʌnd/", "money back"),
 ("patience", "p47_solve", "/ˈpeɪʃəns/", "calm waiting"),
 ("hold", "p47_greet", "/hoʊld/", "wait on the phone"),
]
