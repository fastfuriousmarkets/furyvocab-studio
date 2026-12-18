# FuryVocab Podcast Episode 66: Make and Answer Phone Calls at Work in English (answer, connect, hold, messages, bad lines, end the call)
from pk import part
SCENES = {
 "p66_hello": (("#E2F3FF", "#F5FBFF", "#CFD8E3"), [("📞", 460, 80, 130), ("💼", 690, 90, 110), ("🙂", 640, 240, 90)], "wave", "PHONE CALLS AT WORK"),
 "p66_answer": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("☎️", 460, 80, 130), ("👋", 690, 100, 110), ("🏢", 640, 240, 90)], "speak", "ANSWER THE PHONE"),
 "p66_connect": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("🔀", 460, 80, 130), ("⏸️", 690, 100, 110), ("🎵", 640, 240, 90)], "point", "CONNECT AND HOLD"),
 "p66_reason": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("🎯", 460, 80, 130), ("📋", 690, 100, 110), ("🗓️", 640, 240, 90)], "think", "SAY WHY YOU CALL"),
 "p66_line": (("#FFE9F4", "#FFF7FB", "#E8D3BE"), [("📶", 460, 80, 130), ("🔇", 690, 100, 110), ("🔁", 640, 240, 90)], "oops", "A BAD LINE"),
 "p66_end": (("#FFEBDD", "#FFF7F1", "#E2C2A2"), [("👋", 460, 80, 130), ("📝", 690, 100, 110), ("🌟", 640, 240, 90)], "wave", "END THE CALL"),
}
PARTS = [
 part("intro", "Welcome to the FuryVocab Podcast 🎙️", "p66_hello", """
F Hi everyone, welcome to the FuryVocab podcast. I'm Fury.
L And I'm Leo. When the office phone rings, I hide under my desk.
F Today we fix that. We practice phone calls at work in English.
L Phone calls are hard because I can't see faces.
F That's true. You only have your voice, so clear phrases help a lot.
L Give me phrases. Lots of phrases.
F We'll answer the phone, connect people, put them on hold, say why we call, fix a bad line and end the call.
L Six steps. I can do six steps.
F When you hear your turn, pause the episode and speak out loud.
L Out loud, even in the office?
F Especially in the office. Let's pick up the phone.
"""),
 part("answer", "Part 1 · Answer the Phone ☎️", "p66_answer", """
F At work, we answer with the company name and our name.
L Good morning, Green Tree Design, Leo speaking.
F Leo speaking is a short way to say this is Leo.
L Then I ask, how can I help you?
F Perfect. How can I help you is friendly and professional.
L What if I don't know the caller?
F Ask politely. May I ask who's calling?
L May I ask who's calling. That's softer than who are you.
F Much softer. The caller says, this is Anna from Blue Sky Travel.
L Hi Anna, nice to hear from you.
F If you call someone, say who you are first.
L Hi, this is Leo from Green Tree Design.
F Then ask for the person. Could I speak to Mr Brown, please?
L Could I speak to sounds better than give me Mr Brown.
F Yes. Never say give me on the phone.
L Your turn. Answer the phone with your company and your name. Good morning. |p
F Great. Clear and calm. The caller feels welcome.
"""),
 part("connect", "Part 2 · Connect and Hold 🔀", "p66_connect", """
F Sometimes the caller wants someone else.
L Can I speak to Maria, please?
F You say, one moment, please. I'll put you through.
L Put you through means connect the call.
F Exactly. If you need time, ask, could you hold for a moment?
L Hold means wait on the line.
F And when you come back, say, thank you for holding.
L Or thanks for waiting.
F Both are good. Now, what if Maria is busy?
L I'm afraid she's in a meeting right now.
F I'm afraid is a polite way to give bad news.
L She's not at her desk at the moment.
F At the moment means right now.
L She's out of the office today.
F Then offer something. Would you like to leave a message?
L Or, can I ask her to call you back?
F Call you back means phone you again later.
L Your turn. Say Maria is busy and offer help. I'm afraid. |p
F Very good. Polite, short and helpful.
"""),
 part("reason", "Part 3 · Say Why You're Calling 🎯", "p66_reason", """
F When you make a call, give the reason early.
L I'm calling about the new office chairs.
F I'm calling about is the easiest opening.
L I'm calling to check the delivery date.
F I'm calling to plus a verb also works.
L I'm calling because there's a problem with the order.
F Good. Now people know why you called.
L What if I'm returning a call?
F Say, I'm returning your call from this morning.
L Or, you left me a message yesterday.
F If you want a meeting, ask, are you free on Tuesday?
L Would Tuesday at ten work for you?
F Would it work for you is very natural at work.
L And if they say no?
F Ask, what time suits you best?
L Suits you means is good for you.
F Your turn. Call a colleague and say why you're calling. I'm calling about. |p
L Clear reason, clear call. Nice.
"""),
 part("line", "Part 4 · A Bad Line 📶", "p66_line", """
F Phones break up. People speak fast. It's normal.
L Sorry, I didn't catch that.
F I didn't catch that means I didn't hear it.
L Could you say that again, please?
F Could you speak a little more slowly?
L Slowly. My new favourite word.
F If the line is bad, say, sorry, you're breaking up.
L Breaking up means the sound keeps cutting.
F Then offer a fix. Can I call you back on another line?
L Names are hard too.
F Ask, could you spell that for me?
L And for numbers, I repeat them. So that's zero nine one two, right?
F Repeating numbers is a smart habit.
L Let me read that back to you.
F Read back means repeat to check.
L Your turn. Say you didn't hear and ask them to repeat. Sorry, I didn't catch that. |p
F Excellent. Asking again is professional, not rude.
"""),
 part("end", "Part 5 · End the Call 👋", "p66_end", """
F Ending a call can feel awkward. Here's a clean way.
L First, check the plan. So, you'll send the file by Friday?
F Yes, summarize the next step.
L Then I say, great, thanks for your help.
F Or, thanks for calling.
L Is there anything else I can help you with?
F That's a polite last question.
L If they say no, I say, have a nice day.
F Or, speak to you soon.
L What if I need to go?
F Say, sorry, I have to go now. I'll call you later.
L Not, bye, I go now.
F Right. Add a short reason if you can. I have another call in a minute.
L Your turn. Sum up the plan and end the call. So, you'll. |p
F Smooth ending. The caller is happy.
"""),
 part("fix", "Quick Fixes 🔧", "p66_hello", """
F Let's fix some phone mistakes.
L Number one. Who are you?
F Say, may I ask who's calling?
L Number two. Wait. Wait.
F Say, could you hold for a moment, please?
L Number three. I am Leo. Hello.
F Say, hi, this is Leo.
L On the phone, this is, not I am.
F Number four. What? What?
L Say, sorry, could you say that again?
F Your turn. Fix this one. I want Mr Brown. |p
L Could I speak to Mr Brown, please?
F Perfect. Now you sound like a pro.
"""),
 part("practice", "Practice · A Full Work Call 🎧", "p66_hello", """
F Now a full call. I'm the receptionist. Leo is the caller.
F Good afternoon, Bright Office, Fury speaking. How can I help you?
L Hi, this is Leo from Green Tree Design. Could I speak to Mr Brown, please?
F One moment, please. I'm afraid he's in a meeting right now. Would you like to leave a message?
L Yes, please. I'm calling about the office chairs. Could he call me back?
F Of course. Could you spell your name for me?
L L, E, O. Leo.
F Thanks. And your number?
L Zero nine one two, three four five, six seven eight.
F Let me read that back. Zero nine one two, three four five, six seven eight.
L That's right.
F Great. I'll ask him to call you back this afternoon.
L Thanks for your help. Have a nice day.
F You too. Now your turn. You're the caller. Say hello and ask for Mr Brown. |p
F Next, give your reason. I'm calling about. |p
F And end the call politely. Thanks for your help. |p
L We did it. No hiding under the desk.
"""),
 part("recap", "Wrap Up and Quiz 📝", "p66_hello", """
F Let's review. How do you ask a caller's name politely? |p
L May I ask who's calling?
F What does put you through mean? |p
L Connect the call.
F What do you say when someone waited? |p
L Thank you for holding.
F How do you start your reason? |p
L I'm calling about.
F What do you say when you didn't hear? |p
L Sorry, I didn't catch that.
F What does breaking up mean on the phone? |p
L The sound keeps cutting.
F Excellent. Your challenge is to practice one work call today, even with a friend.
L Work English packs and more practice are at english dot fast furious markets dot com.
F Thanks for listening, and speak to you soon.
L Bye! Leo speaking. Wait, the episode is over.
"""),
]
VOCAB = [
 ("speaking", "p66_answer", "/ˈspiːkɪŋ/", "this is me on the phone"),
 ("who's calling", "p66_answer", "/huːz ˈkɔːlɪŋ/", "the name of the caller"),
 ("put through", "p66_connect", "/pʊt θruː/", "connect the call"),
 ("hold", "p66_connect", "/hoʊld/", "wait on the line"),
 ("call back", "p66_connect", "/kɔːl bæk/", "phone again later"),
 ("I'm calling about", "p66_reason", "/aɪm ˈkɔːlɪŋ əˈbaʊt/", "the reason for my call"),
 ("catch", "p66_line", "/kætʃ/", "hear and understand"),
 ("breaking up", "p66_line", "/ˈbreɪkɪŋ ʌp/", "the sound keeps cutting"),
]
