# FuryVocab Podcast Episode 32: Meetings in English (join, update, interrupt politely, disagree, wrap up)
from pk import part
SCENES = {
 "p32_hello": ("OFFICE", [("📅", 460, 80, 130), ("💬", 700, 70, 110), ("☕", 650, 230, 90)], "wave", "MEETING ENGLISH"),
 "p32_join": ("OFFICE", [("🚪", 460, 80, 130), ("🎧", 690, 100, 110), ("🙋", 640, 240, 90)], "wave", None),
 "p32_update": (("#E2F3FF", "#F5FBFF", "#CFD8E3"), [("📊", 460, 80, 130), ("✅", 690, 100, 110), ("🚧", 640, 240, 90)], "point", "YOUR UPDATE"),
 "p32_interrupt": ("OFFICE", [("✋", 460, 80, 130), ("⏸️", 690, 100, 110), ("💬", 640, 240, 90)], "warn", None),
 "p32_disagree": (("#FFF1E0", "#FFF9F2", "#E8C9A8"), [("🤝", 460, 80, 130), ("⚖️", 690, 100, 110), ("💡", 640, 240, 90)], "think", "DISAGREE NICELY"),
 "p32_wrap": ("OFFICE", [("📝", 460, 80, 130), ("📌", 690, 100, 110), ("👋", 640, 240, 90)], "yay", None),
}
PARTS = [
 part("intro", "Welcome to the FuryVocab Podcast 🎙️", "p32_hello", """
F Hi everyone, welcome to the FuryVocab podcast. I'm Fury.
L And I'm Leo, and I have survived forty meetings by smiling and nodding.
F Did anyone notice?
L Yes. Once my boss asked, Leo, what do you think? And I said, yes.
F Yes to what?
L Nobody knows. I'm apparently in charge of the holiday party now.
F Today we make sure that never happens to our listeners. We'll learn how to join a meeting, give an update, interrupt politely, disagree and finish.
L These phrases work in an office and on a video call.
F When you hear your turn, pause and say your answer out loud.
L Let's start the meeting. On time, for once.
"""),
 part("join", "Part 1 · Joining the Meeting 🚪", "p32_join", """
F The first minute is small and friendly. Morning everyone. Can you all hear me?
L And if the answer is no?
F Then someone says, you're breaking up. That means your sound keeps cutting out.
L Not that you're ending a relationship with the team.
F Exactly. You can say, let me rejoin. To rejoin means leave and come back in.
L If you arrive after the start, what do you say?
F Sorry to jump in late. Please carry on. Carry on means continue.
L So you don't make everyone stop and listen to your story about the elevator.
F Right. Save the story for lunch. If you're the host, you might say, let's get started.
L And to show the plan, here's the agenda for today.
F The agenda is the list of topics. You can ask, could we add one item to the agenda?
L An item is one point on that list.
F Your turn. You join late. What do you say? Sorry to. |p
L Short and smooth. No elevator story. Well done.
"""),
 part("update", "Part 2 · Giving Your Update 📊", "p32_update", """
F Soon someone says, can you give us a quick update?
L This is where my mind goes completely white.
F Use three steps. What's done, what's next, and what's blocking you.
L Three boxes. I like boxes.
F Box one. So far, we've finished the first draft.
L So far means until now. A draft is a version that isn't final.
F Box two. Next, we're going to test it with a few users.
L Box three. The only blocker is that we're still waiting for the budget.
F A blocker is something that stops your progress. It sounds professional, not like a complaint.
L Can I say we're on track?
F Yes. On track means things are going as planned. Behind schedule means they're late.
L And ahead of schedule means early, which I've heard exists.
F It does. Here's the whole update. So far we've finished the draft. Next we'll test it. We're on track.
L Fifteen seconds and everybody's happy.
F Your turn. Give an update about anything, even your laundry. So far I've. |p
L I've washed it. Next, I'll ignore it for a week. The blocker is me.
"""),
 part("interrupt", "Part 3 · Interrupting Politely ✋", "p32_interrupt", """
F Sometimes you need to speak while someone else is talking.
L In my family we just speak louder.
F At work, try, sorry to interrupt, but I have a quick question.
L Or, can I just add something here?
F Just makes it sound small and polite.
L If you didn't understand, what then?
F Could you walk me through that again? Walk me through means explain it step by step.
L I love that one. It sounds curious, not lost.
F Another one, just to make sure I understand, you mean the deadline moved, right?
L Checking your understanding is a smart habit.
F And if someone interrupts you, you can say, let me just finish my point.
L Polite but firm, like a fox protecting a snack.
F If two people start talking at once, say, sorry, go ahead.
L Go ahead means you speak first.
F Your turn. Interrupt politely with a question. Sorry to interrupt. |p
L Great. Your question now gets heard, and nobody is annoyed.
"""),
 part("disagree", "Part 4 · Disagreeing Without a Fight ⚖️", "p32_disagree", """
F Disagreeing is normal. The trick is to soften it.
L So not, that's a terrible idea?
F Definitely not. Start with the good part. I see your point, but I'm a bit worried about the cost.
L I see your point shows you listened.
F You can also say, I'm not sure that will work, and explain why.
L Or offer a different path. What if we tried it with a small group first?
F What if is wonderful, because it turns a no into an idea.
L And if you agree?
F That makes sense. I'm on board. On board means you support the plan.
L I'm on board, even though I'm not on a boat.
F If you need time, say, can I think about it and get back to you?
L Get back to you means answer later.
F This would have saved you from the holiday party.
L It would have saved the whole party from me.
F Your turn. Someone wants a meeting every morning at seven. Disagree politely. |p
L Beautiful. You said no, and you still have friends.
"""),
 part("wrap", "Part 5 · Wrapping Up 📝", "p32_wrap", """
F A good meeting ends with clear actions.
L Not with everyone slowly turning off their cameras.
F Say, before we wrap up, let's confirm the next steps. Wrap up means finish.
L Then name who does what. I'll send the notes, and Sam will book the room.
F These are called action items. Each one needs a person and a time.
L For example, I'll share the file by tomorrow morning.
F If you run out of time, say, let's take this offline.
L Offline here means discuss it later, outside this meeting.
F And to close, thanks everyone, that's all from me.
L Or, I'll give you ten minutes back. People love that sentence.
F It might be the most popular sentence in business.
L Your turn. End a meeting with one next step. Before we wrap up. |p
F Excellent. Clear, kind and finished on time.
"""),
 part("practice", "Practice · A Five Minute Meeting 📅", "p32_update", """
F Now listen to a whole short meeting. I'm the host, and Leo is reporting on a new website.
L Morning everyone. Sorry, can you all hear me now?
F Loud and clear. Let's get started. The agenda today is the launch date. Leo, can you give us a quick update?
L Sure. So far, we've finished the main pages and fixed the biggest bugs.
F Great. And what's next?
L Next, we're going to write the help section.
F Is anything blocking you?
L The only blocker is that we're still waiting for the photos.
F Sorry to interrupt, but when are the photos due?
L Good question. The designer said Thursday.
F I see. Could we launch without them and add them later?
L I see your point, but I'm a bit worried the pages will look empty.
F That makes sense. What if we use simple drawings for the first week?
L I'm on board with that.
F Excellent. Before we wrap up, Leo asks the designer for drawings, and I'll move the date on the calendar.
L I'll send that message this afternoon. Thanks everyone.
F Your turn. You're in Leo's chair. Give your update in three boxes. So far. |p
L Now disagree gently with the idea of launching tomorrow. |p
F And close the meeting with one action item. |p
L You ran that better than I ever have.
"""),
 part("recap", "Review & Quiz 📝", "p32_hello", """
F Quiz time. Answer before Leo does.
F What do we call the list of topics for a meeting? |p
L The agenda.
F Your sound keeps cutting out. People say you're what? |p
L Breaking up.
F What's a phrase that means explain it step by step? |p
L Walk me through it.
F How do you say you support the plan? |p
L I'm on board.
F And what means discuss it later, outside this meeting? |p
L Take it offline.
F Brilliant work. Your challenge today is to prepare a three box update about your own week.
L Done, next and blocker. Practice more with Career English packs at english dot fast furious markets dot com.
F Thanks for listening, and see you next time.
L Bye! I have a party to organize.
"""),
]
VOCAB = [
 ("breaking up", "p32_join", "/ˈbreɪkɪŋ ʌp/", "your sound keeps cutting out"),
 ("carry on", "p32_join", "/ˈkæri ɑːn/", "continue"),
 ("agenda", "p32_join", "/əˈdʒendə/", "the list of topics"),
 ("so far", "p32_update", "/soʊ fɑːr/", "until now"),
 ("blocker", "p32_update", "/ˈblɑːkɚ/", "something that stops progress"),
 ("on track", "p32_update", "/ɑːn træk/", "going as planned"),
 ("walk me through", "p32_interrupt", "/wɔːk miː θruː/", "explain step by step"),
 ("go ahead", "p32_interrupt", "/ɡoʊ əˈhed/", "you speak first"),
 ("see your point", "p32_disagree", "/siː jʊr pɔɪnt/", "I understand your idea"),
 ("on board", "p32_disagree", "/ɑːn bɔːrd/", "supporting the plan"),
 ("wrap up", "p32_wrap", "/ræp ʌp/", "finish"),
 ("action items", "p32_wrap", "/ˈækʃən ˈaɪtəmz/", "tasks with a person and a time"),
]
