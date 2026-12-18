# FuryVocab Podcast Episode 59: Give a Short Presentation in English (opening, signposting, slides, questions and thanks)
from pk import part
SCENES = {
 "p59_hello": (("#E2F3FF", "#F5FBFF", "#CFD8E3"), [("🎤", 460, 80, 130), ("📊", 690, 90, 110), ("👏", 640, 240, 90)], "wave", "SHORT PRESENTATION"),
 "p59_open": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("👋", 460, 80, 130), ("🎯", 690, 100, 110), ("🙂", 640, 240, 90)], "speak", "THE OPENING"),
 "p59_signpost": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("🧭", 460, 80, 130), ("1️⃣", 690, 100, 110), ("2️⃣", 640, 240, 90)], "point", "SIGNPOSTING"),
 "p59_slides": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("📈", 460, 80, 130), ("🖥️", 690, 100, 110), ("🔍", 640, 240, 90)], "think", "TALKING ABOUT SLIDES"),
 "p59_questions": (("#FFE9F4", "#FFF7FB", "#E8D3BE"), [("🙋", 460, 80, 130), ("❓", 690, 100, 110), ("💡", 640, 240, 90)], "yay", "QUESTIONS"),
 "p59_thanks": (("#FFEBDD", "#FFF7F1", "#E2C2A2"), [("🙏", 460, 80, 130), ("📝", 690, 100, 110), ("🌟", 640, 240, 90)], "wave", "THE CLOSING"),
}
PARTS = [
 part("intro", "Welcome to the FuryVocab Podcast 🎙️", "p59_hello", """
F Hi everyone, welcome to the FuryVocab podcast. I'm Fury.
L And I'm Leo. My hands shake when I stand up to speak.
F Today we practice a short presentation in English.
L Five minutes, one team, many nervous faces.
F A good short talk has a start, a middle and an end.
L Today we learn the words for each one.
F We start with the opening, then signposting, slides, questions and thanks.
L Signposting sounds like a road trip.
F It is a little like that. You tell people where you are going.
L When you hear your turn, pause and speak.
F Let's stand up and begin.
"""),
 part("open", "Part 1 · A Strong Opening 👋", "p59_open", """
F The first ten seconds matter most.
L Good morning, everyone. Thank you for coming.
F Say hello, say thanks, then say who you are.
L My name is Leo, and I work in the design team.
F Next, say what the talk is about.
L Today I'm going to talk about our new customer survey.
F I'm going to talk about is a clean opening phrase.
L Then give people a reason to listen.
F By the end, you'll know three simple ways to improve our service.
L By the end means when I finish speaking.
F You can also start with a question.
L How many of you have waited too long for a reply?
F A question wakes up the room.
L Say it calmly and look at your audience.
F Audience means the people who listen to you.
L Your turn. Say hello and say what your talk is about. Good morning everyone. Today I'm going to. |p
F Clear and friendly. Your audience is already with you.
"""),
 part("signpost", "Part 2 · Signposting 🧭", "p59_signpost", """
F Signposting means telling people the order of your talk.
L I'll start with the problem, then show the results, and finish with next steps.
F Start with, then and finish with are your three signs.
L First, let me explain the background.
F Let me explain is polite and easy.
L Now, let's move on to the results.
F Move on to means go to the next part.
L That brings me to my last point.
F My last point tells people the end is near.
L It's a relief for the listeners.
F Smiles, mostly.
L To go back, say, as I mentioned earlier.
F As I mentioned earlier means I said it before.
L To add a detail, say, let me give you an example.
F An example makes any idea clear.
L Your turn. Tell the audience your three parts. I'll start with. |p
F Great. Now nobody is lost.
"""),
 part("slides", "Part 3 · Talking About Slides 📈", "p59_slides", """
F Slides help, but you are the main show.
L As you can see on this slide, sales went up.
F As you can see is the classic phrase.
L Let me draw your attention to this number.
F Draw your attention to means ask people to look here.
L This chart shows how our users grew over six months.
F Shows is a simple and strong verb.
L The blue line represents last year. The green line represents this year.
F Represents means stands for.
L Notice the sharp rise in the spring.
F A sharp rise means a fast, big increase.
L There was a slight drop in the summer.
F A slight drop means a small decrease.
L Don't read every word on your slide.
F Slides are a map. Your voice is the trip.
L Your turn. Describe a line going up. As you can see, the line. |p
F Nice. The chart is proud of you.
"""),
 part("questions", "Part 4 · Questions From the Audience ❓", "p59_questions", """
F After the talk, people ask questions.
L Does anyone have any questions?
F Say it with a smile, and wait a few seconds.
L Waiting feels long, but it's okay.
F Someone asks, could you go back to the last slide?
L Of course. Let me bring it up again.
F Bring up means show on the screen.
L If you don't hear it, say, sorry, could you repeat that?
F If it's tough, say, that's a good question.
L It gives you a moment to think.
F If you don't know, say, I'm not sure. I'll find out and get back to you.
L Get back to you means answer you later.
F That's honest, and honest is good.
L To check the answer, say, does that answer your question?
F Your turn. Answer a hard question politely. That's a good question. |p
L Calm and professional. The room trusts you.
"""),
 part("thanks", "Part 5 · A Clear Closing 🙏", "p59_thanks", """
F Close with a short summary.
L To sum up, we need clearer emails, faster replies and friendlier answers.
F To sum up means in short.
L Then say the key message again.
F The main thing to remember is, listen first.
L That's the part people remember on the way home.
F Next, say thank you.
L Thank you for your time and your attention.
F Attention means careful listening.
L Finish with an invitation.
F Please feel free to contact me if you have more questions.
L Feel free means you are welcome to.
F Then stop talking. Smile. Breathe.
L Don't add five more sentences.
F Your turn. Sum up in one sentence and say thanks. To sum up. |p
L Strong finish. Now the applause.
"""),
 part("fix", "Quick Fixes 🔧", "p59_hello", """
F Let's fix some presentation mistakes.
L Number one. Today I will talk about to you about the survey.
F Cut the extra word. Say, I will talk about the survey.
L Number two. Reading the whole slide aloud.
F Say the key point and add one example.
L Number three. Saying, sorry for my bad English, at the start.
F Skip it. Say, let's begin.
L Number four. Looking only at the screen.
F Look at your audience. Eyes up.
L Your turn. Say one clean opening sentence. Let's begin. |p
F Good. Confident beats perfect.
"""),
 part("practice", "Practice · A Two Minute Talk 🎧", "p59_hello", """
F Now a mini talk. I'm the speaker. Leo is in the audience.
F Good morning, everyone. Today I'm going to talk about three habits for better meetings.
F I'll start with timing, then move on to notes, and finish with follow up.
F As you can see on this slide, short meetings work best.
F To sum up, start on time, take notes and send a message after.
F Thank you for your attention. Does anyone have any questions?
L Yes, could you go back to the second slide?
F Of course. Let me bring it up again.
F Your turn. You're the speaker. Open your talk. |p
L Move on to your second point. |p
F Close and thank the audience. |p
L Excellent. You can present anywhere.
"""),
 part("recap", "Review and Quiz 📝", "p59_hello", """
F Quiz time. Answer before Leo does.
F What do you say to tell the order of your talk? |p
L Signposting.
F What does draw your attention to mean? |p
L Ask people to look here.
F What is a small decrease called? |p
L A slight drop.
F What do you say when you will answer later? |p
L I'll get back to you.
F What phrase starts your closing summary? |p
L To sum up.
F Excellent. Your challenge is to give a thirty second talk today.
L Work English and more practice are at english dot fast furious markets dot com.
F Thanks for listening, and see you next time.
L Bye! I'm going to practice on the printer.
"""),
]
VOCAB = [
 ("audience", "p59_open", "/ˈɔːdiəns/", "people who listen"),
 ("signposting", "p59_signpost", "/ˈsaɪnpoʊstɪŋ/", "telling the order"),
 ("move on to", "p59_signpost", "/muːv ɑːn tuː/", "go to the next part"),
 ("draw attention to", "p59_slides", "/drɔː əˈtenʃn tuː/", "ask people to look"),
 ("represents", "p59_slides", "/ˌreprɪˈzents/", "stands for"),
 ("sharp rise", "p59_slides", "/ʃɑːrp raɪz/", "fast big increase"),
 ("get back to you", "p59_questions", "/ɡet bæk tuː juː/", "answer you later"),
 ("to sum up", "p59_thanks", "/tuː sʌm ʌp/", "in short"),
]
