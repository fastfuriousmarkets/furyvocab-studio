# FuryVocab Podcast Episode 35: Talk About School and Studying in English
from pk import part
SCENES = {
 "p35_hello": (("#E9F4FF", "#F7FBFF", "#E2C9A8"), [("🎓", 460, 80, 130), ("📚", 700, 70, 110), ("✏️", 650, 230, 90)], "wave", "STUDY TALK"),
 "p35_what": (("#E9F4FF", "#F7FBFF", "#E2C9A8"), [("🏫", 460, 80, 130), ("🧪", 690, 100, 110), ("💻", 640, 240, 90)], "speak", None),
 "p35_habit": ("ROOM", [("⏰", 460, 80, 130), ("📝", 690, 100, 110), ("🎧", 640, 240, 90)], "point", "STUDY HABITS"),
 "p35_exam": (("#FFEBDD", "#FFF7F1", "#E2C2A2"), [("📄", 460, 80, 130), ("😰", 690, 100, 110), ("💯", 640, 240, 90)], "warn", None),
 "p35_help": ("CAFE", [("🙋", 460, 80, 130), ("❓", 690, 100, 110), ("🤝", 640, 240, 90)], "think", "ASK FOR HELP"),
 "p35_memory": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("🧠", 460, 80, 130), ("🔁", 690, 100, 110), ("😴", 640, 240, 90)], "yay", None),
}
PARTS = [
 part("intro", "Welcome to the FuryVocab Podcast 🎙️", "p35_hello", """
F Hi everyone, welcome to the FuryVocab podcast. I'm Fury.
L And I'm Leo, a lifelong student of snacks.
F Today we talk about studying. Whether you're at university, taking an evening course or learning alone at home.
L Someone asked me, what are you studying? And I said, I am studying very hard.
F That answers how, not what.
L They waited. I added, very very hard.
F Today we'll fix that. Your subject, your habits, exams, asking for help and remembering things.
L Adults, this is for you too. Learning doesn't stop when school does.
F When you hear your turn, pause and answer out loud.
L Open your imaginary notebook.
"""),
 part("what", "Part 1 · What Are You Studying? 🏫", "p35_what", """
F The usual question is, what are you studying?
L Answer with the subject. I'm studying biology.
F Or, I'm majoring in design. In the United States, your major is your main subject.
L In Britain, people often say, I'm doing a degree in history.
F A degree is what you get when you finish university.
L What if it's a short class?
F I'm taking a course in photography. Take a course is the natural verb.
L Not make a course, unless you're the teacher.
F Good point. For learning alone, say, I'm teaching myself to code.
L Teaching myself sounds impressive, even if it's just videos in bed.
F Then add why. I need it for my job. I've always been curious about it.
L And how it's going. It's challenging, but I'm enjoying it.
F Challenging means difficult in an interesting way.
L Your turn. What are you learning right now, and why? I'm. |p
F Great. That's an answer people can continue.
"""),
 part("habit", "Part 2 · Study Habits ⏰", "p35_habit", """
L How do I talk about the way I study?
F Use usually, often or tend to. I tend to study at night.
L Tend to means it's your usual habit.
F I'm an early bird, I study before breakfast.
L I'm a night owl. An early bird likes mornings, a night owl likes late nights.
F Now some strong verbs. I review my notes. Review means look at them again.
L I highlight the key parts. Then I have a yellow book.
F If everything is yellow, nothing is important.
L That explains a lot.
F I take breaks. I break big tasks into small ones.
L And the bad habit. I keep putting it off.
F Putting off means delaying. Very honest phrase.
L The formal word is procrastinate, which I will explain tomorrow.
F Very funny. Your turn. Describe one good habit and one bad habit. I tend to. |p
L If your bad habit is your phone, you're not alone.
"""),
 part("exam", "Part 3 · Tests and Exams 📄", "p35_exam", """
F Now the scary word. Exams.
L Do you take an exam or make an exam?
F Students take an exam or sit an exam. Teachers write it.
L If I succeed, I passed. If not, I failed.
F If you did extremely well, you can say, I aced it.
L I aced it sounds very cool.
F Before an exam, people revise or study. To cram means study a lot at the last minute.
L I crammed everything into one night and remembered the cover of the book.
F Classic. About feelings, you might say, I'm nervous, or, my mind went blank.
L Mind went blank means you suddenly can't remember anything.
F And a deadline for written work. It's due on Friday.
L Due means that's the latest time to hand it in.
F Hand in means give your work to the teacher.
L Wish someone luck with, fingers crossed, or, you've got this.
F Your turn. How do you usually feel before a test? Before a test, I. |p
L Whatever you said, you've got this.
"""),
 part("help", "Part 4 · Asking for Help 🙋", "p35_help", """
F Asking is a study skill, not a weakness.
L But I don't want to sound lost.
F Then be specific. I'm stuck on question three.
L Stuck means you can't move forward.
F Could you explain the difference between these two?
L Could you give me an example?
F I understand the first part, but I'm not sure about the second.
L That shows you've tried.
F To ask a classmate, can I borrow your notes? I missed the lesson.
L To catch up means get to the same level as everyone else.
F Yes. I need to catch up on last week.
L And after the help?
F That makes sense now, thank you. Or, now it clicks.
L Now it clicks means suddenly you understand.
F Your turn. Ask a teacher about something confusing. I'm stuck on. |p
L Excellent question. A good teacher just smiled.
"""),
 part("memory", "Part 5 · Making It Stick 🧠", "p35_memory", """
F Last part. How to remember what you learn.
L Please. My memory has holes.
F One, test yourself instead of only reading again.
L So close the book and try to say it.
F Two, space it out. A little today, a little in three days, a little next week.
L Space it out means leave gaps between sessions.
F Three, say it aloud and use it in your own sentence.
L Four, sleep. Your brain sorts things while you rest.
F So staying up all night is not a great plan.
L To stay up means not go to bed.
F Five, teach someone else. If you can explain it simply, you know it.
L I'll teach my plant. It never interrupts.
F Your turn. Which tip will you try this week? I'm going to. |p
L Great choice. Your future self says thank you.
"""),
 part("practice", "Practice · Study Buddies 📚", "p35_memory", """
F Let's hear two classmates planning to study together. Listen.
L Hey, how's the assignment going?
F Slowly. I'm stuck on the second part.
L Me too. I kept putting it off until last night.
F Do you want to study together this afternoon?
L Yes please. I need to catch up. I missed the last lesson.
F You can borrow my notes. They're mostly drawings, but they're good.
L Thank you. When is it due again?
F On Friday. So we have time, but not too much.
L Could you explain the difference between the two methods?
F Sure. The first one is quick, the second one is more careful.
L Oh, now it clicks. That's much clearer than the book.
F Shall we test each other afterwards?
L Good idea. It helps more than reading the same page again.
F Let's meet in the library at three, then.
L See you there. I'll bring the snacks, quietly.
F Your turn. Your classmate asks, how's the assignment going? Answer. |p
L Ask to borrow some notes, and say why. |p
F Ask someone to explain one thing you don't understand. |p
L And suggest a time and place to study together. |p
"""),
 part("recap", "Review & Quiz 📝", "p35_hello", """
F Quiz time. Answer before Leo does.
F Which verb goes with a course? |p
L Take a course.
F What's a person who likes studying late at night? |p
L A night owl.
F What does cram mean? |p
L Study a lot at the last minute.
F If you can't move forward, you're what? |p
L Stuck.
F And what means give your work to the teacher? |p
L Hand it in.
F Well done, students. Today's challenge, learn three words, then test yourself tonight.
L The website has smart review that brings words back for you. Try it at english dot fast furious markets dot com.
F Thanks for listening. See you in class.
L Bye! I'm off to teach my plant.
"""),
]
VOCAB = [
 ("major", "p35_what", "/ˈmeɪdʒɚ/", "your main subject at university"),
 ("degree", "p35_what", "/dɪˈɡriː/", "what you earn at university"),
 ("challenging", "p35_what", "/ˈtʃælɪndʒɪŋ/", "difficult but interesting"),
 ("tend to", "p35_habit", "/tend tuː/", "usually do"),
 ("night owl", "p35_habit", "/ˈnaɪt aʊl/", "someone who likes late nights"),
 ("putting off", "p35_habit", "/ˈpʊtɪŋ ɔːf/", "delaying"),
 ("cram", "p35_exam", "/kræm/", "study a lot at the last minute"),
 ("hand in", "p35_exam", "/hænd ɪn/", "give your work to the teacher"),
 ("stuck", "p35_help", "/stʌk/", "unable to move forward"),
 ("catch up", "p35_help", "/kætʃ ʌp/", "reach the same level again"),
 ("space it out", "p35_memory", "/speɪs ɪt aʊt/", "leave gaps between sessions"),
 ("stay up", "p35_memory", "/steɪ ʌp/", "not go to bed"),
]
