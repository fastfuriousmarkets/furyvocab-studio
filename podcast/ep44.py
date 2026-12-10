# FuryVocab Weekend Special: Look Back on Your Year in English (best moments, hard parts, things learned, thank yous), with shadowing
from pk import part
SCENES = {
 "s44_intro": (("#2B3A67", "#45578F", "#3A4570"), [("🎆", 450, 70, 140), ("📸", 690, 80, 120), ("📖", 640, 250, 80)], "wave", "MY YEAR"),
 "s44_best": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("🏆", 460, 80, 130), ("📸", 690, 100, 110), ("😄", 640, 250, 80)], "yay", "BEST MOMENTS"),
 "s44_hard": (("#E2F3FF", "#F5FBFF", "#CFD8E3"), [("⛰️", 460, 80, 130), ("🌧️", 690, 100, 110), ("💪", 640, 250, 80)], "think", "HARD PARTS"),
 "s44_learn": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("🌱", 460, 80, 130), ("🎓", 690, 100, 110), ("💡", 640, 250, 80)], "point", "NEW THINGS"),
 "s44_thanks": (("#FFF0F6", "#FFF8FB", "#E8D3BE"), [("💌", 460, 80, 130), ("🤝", 690, 100, 110), ("💗", 640, 250, 80)], "speak", "THANK YOU"),
 "s44_shadow": ("ROOM", [("🎧", 460, 80, 130), ("🔁", 690, 100, 110), ("🗣️", 640, 250, 80)], "listen", "SHADOW IT"),
}
STORY = ["This year started quietly.", "In spring, I finally learned to ride a bike.", "I fell off twice, and I got up three times.", "Over the summer, I visited an old friend.",
         "We talked until the sun came up.", "In autumn, work got really busy.", "There were days when I wanted to give up.", "I'm glad I didn't.",
         "Looking back, the small moments were the best ones.", "I'm proud of how far I've come."]
def story(lines): return "\n".join(f"F {t} |p" for t in lines)
def full(who, lines): return "\n".join(f"{who} {t}" for t in lines)
PARTS = [
 part("intro", "Welcome to a Special Episode 📖", "s44_intro", """
F Welcome to a weekend special on FuryVocab. Today we look back on a whole year.
L You can listen at any time of year. Birthdays are a good moment too.
F We'll talk about the best moments, the hard parts, new things you learned and people to thank.
L Then we shadow a short story about a year.
F You'll use the past simple and the present perfect a lot.
L Past simple for a finished time, like in May. Present perfect for your life up to now.
F When you hear your turn, pause and speak.
L Get your memories ready.
"""),
 part("best", "Part 1 · Best Moments 🏆", "s44_best", """
F Start with a highlight. The highlight of my year was my sister's wedding.
L A highlight is the best part.
F Or, one moment that stands out is the day I got my results.
L Stand out means is easy to remember.
F You can say, it was the first time I had seen the sea.
L Careful. The first time I had seen is for something before another past moment.
F Add feelings. I was over the moon.
L Over the moon means very happy.
F It meant a lot to me.
L And to ask a friend, what was the best part of your year?
F Good follow up questions are, how did you feel, and who was with you?
L Mine was finding money in an old coat.
F That's a highlight?
L It was a big moment.
F Your turn. The highlight of my year was. |p
L What a lovely moment.
"""),
 part("hard", "Part 2 · The Hard Parts ⛰️", "s44_hard", """
F A real story has hard parts too.
L Share only what you want to share.
F You can say, it was a challenging year.
L Challenging means difficult but possible.
F There were some ups and downs.
L Ups and downs means good times and bad times.
F I struggled with my new schedule at first.
L Struggle means find something hard.
F But I stuck with it.
L Stick with it means continue and not stop.
F Things got better in the end.
L If a friend shares something hard, say, that sounds tough, I'm glad you're here.
F Listening is more important than advice.
L You can also say, you handled that really well.
F Your turn. Tell one challenge you got through. I struggled with, but. |p
L You did well. Really.
"""),
 part("learn", "Part 3 · Things You Learned 🌱", "s44_learn", """
F What's new this year? I've learned to cook three dishes.
L I've learned, because it's still true now.
F I took up swimming.
L Take up means start a hobby.
F I've been getting better at saying no.
L Get better at plus ing means improve.
F I figured out that mornings suit me.
L Figure out means understand after some thought.
F I gave public speaking a go.
L Give something a go means try it.
F And I've started learning English every day.
L Look at you. Right now.
F Your turn. Name one new thing. This year I've learned to. |p
L Impressive. Add it to your list.
"""),
 part("thanks", "Part 4 · Saying Thank You 💌", "s44_thanks", """
F A good way to close a year is to thank people.
L I just wanted to say thank you for everything.
F Be specific. Thank you for listening when I was stressed.
L For plus ing. Thank you for helping me move.
F I couldn't have done it without you.
L It means you were very important.
F I really appreciate your patience.
L Appreciate means feel grateful for.
F And the answer can be, it was my pleasure.
L Or, anytime. That means I'm always happy to help.
F You can end with, here's to another year together.
L I'd like to thank my kettle.
F Very touching.
F Your turn. Thank one person. Thank you for. |p
L Send them that message today.
"""),
 part("listen", "Shadowing · Listen First 🎧", "s44_shadow", "F Now a short story about one year. Just listen.\n" + full("F", STORY) + """
L That was gentle.
F Fell off means dropped from the bike. Got up means stood again.
L Came up is for the sun rising.
F Now repeat after me, one sentence at a time.
"""),
 part("repeat", "Shadowing · Repeat After Me 🔁", "s44_shadow", story(STORY) + "\nL Notice, I'm glad I didn't. The strong word is didn't. Say it again. |p\nF Now shadow it at natural speed. Speak along with Leo."),
 part("shadow", "Shadowing · Speak Along 🗣️", "s44_shadow", full("L", STORY) + "\nF Well done. That's a whole year in English."),
 part("yours", "Make It Yours ✨", "s44_learn", """
F Now tell your own year in four sentences.
L Spring, summer, autumn and winter. Or beginning, middle and end.
F At the start of the year, I. |p
L In the middle of the year, I. |p
F Later on, I. |p
L And looking back, I'm proud of. |p
F If you did that without stopping, wonderful.
L If you stopped, also wonderful. Do it once more tomorrow.
F Record yourself, and listen again next month.
L You'll hear the difference.
"""),
 part("recap", "Wrap Up 🏆", "s44_intro", """
F Quick check. What is the best part of something called? |p
L The highlight.
F What means continue and not stop? |p
L Stick with it.
F What means start a hobby? |p
L Take up.
F What means try something? |p
L Give it a go.
F Thank you for spending time with us.
L You can keep practicing at english dot fast furious markets dot com.
F See you next time.
L Bye! I'm going to thank my kettle in person.
"""),
]
VOCAB = [
 ("highlight", "s44_best", "/ˈhaɪlaɪt/", "the best part"),
 ("over the moon", "s44_best", "/ˈoʊvər ðə muːn/", "very happy"),
 ("ups and downs", "s44_hard", "/ʌps ən daʊnz/", "good and bad times"),
 ("stuck with it", "s44_hard", "/stʌk wɪð ɪt/", "did not stop"),
 ("took up", "s44_learn", "/tʊk ʌp/", "started a hobby"),
 ("figured out", "s44_learn", "/ˈfɪɡjərd aʊt/", "understood"),
 ("appreciate", "s44_thanks", "/əˈpriːʃieɪt/", "feel grateful for"),
]
