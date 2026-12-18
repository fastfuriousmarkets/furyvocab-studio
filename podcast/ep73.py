# FuryVocab Podcast Episode 73: Writing Work Emails in English (start, ask, attach, follow up, close)
from pk import part
SCENES = {
 "p73_hello": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("📧", 460, 80, 130), ("💻", 690, 90, 110), ("🙂", 640, 240, 90)], "wave", "WORK EMAILS"),
 "p73_start": (("#E8F1FF", "#F7FAFF", "#CFD8E3"), [("👋", 460, 80, 130), ("✉️", 690, 100, 110), ("🖊️", 640, 240, 90)], "point", "START THE EMAIL"),
 "p73_ask": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("🙋", 460, 80, 130), ("❓", 690, 100, 110), ("📋", 640, 240, 90)], "think", "ASK POLITELY"),
 "p73_attach": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("📎", 460, 80, 130), ("📄", 690, 100, 110), ("📊", 640, 240, 90)], "speak", "FILES AND DATES"),
 "p73_follow": (("#FFE9F4", "#FFF7FB", "#E8D3BE"), [("🔁", 460, 80, 130), ("⏰", 690, 100, 110), ("📬", 640, 240, 90)], "oops", "FOLLOW UP"),
 "p73_close": (("#FFEBDD", "#FFF7F1", "#E2C2A2"), [("✅", 460, 80, 130), ("🤝", 690, 100, 110), ("📨", 640, 240, 90)], "yay", "CLOSE THE EMAIL"),
}
PARTS = [
 part("intro", "Welcome to the FuryVocab Podcast 🎙️", "p73_hello", """
F Hi everyone, welcome to the FuryVocab podcast. I'm Fury.
L And I'm Leo. Yesterday I wrote an email to my boss. It said, hey, money, when.
F That's not an email. That's a ransom note.
L That's why we're here. Today we talk about work emails in English.
F Most people write emails every single day at work.
L And a good email is short, clear and polite.
F We'll learn how to start, how to ask, how to talk about files and dates, how to follow up and how to close.
L When I hear my turn, I pause and say my sentence out loud.
F Writing is also speaking in your head. Let's begin.
"""),
 part("start", "Part 1 · Start the Email 👋", "p73_start", """
F Every email starts with a greeting.
L Hi Anna. Is that okay?
F Hi plus a name is fine for colleagues you know.
L For someone new, I write Dear Mr Brown.
F Dear is more formal. Formal means serious and polite.
L Then the first line. I hope you're well.
F A friendly start. Then say why you're writing.
L I'm writing about the meeting on Friday.
F I'm writing about tells them the topic fast.
L Or, just a quick question about the report.
F Just a quick question sounds light and easy.
L Should I write my life story first?
F No. Get to the point. That means say the main thing early.
L Your turn. Start an email to a colleague. Hi Sam, I'm writing about. |p
F Clear start. The reader knows the topic in one line.
"""),
 part("ask", "Part 2 · Ask Politely 🙋", "p73_ask", """
F Now the request. A request is when you ask someone to do something.
L Send me the file.
F That sounds like an order. Add could.
L Could you send me the file, please?
F Much better. Or, would you mind sending me the file?
L Would you mind plus ing. Sending, checking, calling.
F Another one. I was wondering if you could help me with the slides.
L I was wondering sounds very soft.
F Yes. It's good for big favors.
L And when I need it fast?
F Say when, but kindly. Could you send it by Thursday?
L By Thursday means Thursday or before.
F Exactly. Your turn. Ask a colleague for the sales numbers. Could you. |p
L Polite and clear. They will help you.
"""),
 part("attach", "Part 3 · Files and Dates 📎", "p73_attach", """
F Emails often carry files. Let's talk about them.
L Please find the report attached.
F Attached means added to the email.
L Or simpler. I've attached the report.
F Both are fine. Simple is often better.
L Oops. I forgot to attach it.
F Very common. Just write, sorry, here's the file.
L Now dates. Can we meet next Tuesday at ten?
F Good. Add the time zone if people are far away.
L Time zone means the local time in a place.
F Let's say ten a m London time.
L And if the date changes?
F The meeting has been moved to Wednesday.
L Moved means changed to another time.
F Your turn. Tell a colleague you added a file. I've attached. |p
L Great. And don't forget the file.
"""),
 part("follow", "Part 4 · Follow Up 🔁", "p73_follow", """
F Sometimes nobody answers. Then you follow up.
L Follow up means write again about the same thing.
F Right. But be friendly, not angry.
L Not, why don't you answer me?
F No. Try, just following up on my email from Monday.
L Just following up. That's soft.
F Or, I wanted to check if you had a chance to look at it.
L Had a chance means had time.
F Yes. People are busy, so give them an easy way to answer.
L Is Thursday still okay for you?
F A yes or no question is fast to answer.
L How long should I wait before I follow up?
F Usually two or three working days.
L Your turn. Follow up on an email. Just following up on. |p
F Friendly and short. Perfect.
"""),
 part("close", "Part 5 · Close the Email ✅", "p73_close", """
F The end of the email matters too.
L Let me know if you have any questions.
F A great closing line. It invites a reply.
L Thanks in advance.
F In advance means before it happens. Use it for a request.
L I look forward to hearing from you.
F A bit more formal. Good for new clients.
L Then the sign off. Best regards, Leo.
F Best regards, kind regards, or just thanks.
L Not love, Leo?
F Not to your boss. Save love for your mum.
L Your turn. Close an email to a colleague. Let me know if. |p
F And sign off with your name. |p
L Nice. A full, clean ending.
"""),
 part("practice", "Practice · Write a Full Email 🎧", "p73_hello", """
F Now a full email. Listen, then say it with me.
F Hi Sam, I hope you're well.
F I'm writing about the report for Friday.
F Could you send me the sales numbers by Thursday?
F I've attached last month's report for you.
F Let me know if you have any questions.
F Best regards, Fury.
L Lovely. Your turn. Say your greeting and why you're writing. |p
F Now your request with could. |p
F Now your closing line and sign off. |p
L Wonderful. No more ransom notes.
"""),
 part("recap", "Wrap Up and Quiz 📝", "p73_hello", """
F Let's review. What does formal mean? |p
L Serious and polite.
F What does get to the point mean? |p
L Say the main thing early.
F What is a request? |p
L Asking someone to do something.
F What does attached mean? |p
L Added to the email.
F What does follow up mean? |p
L Write again about the same thing.
F What does in advance mean? |p
L Before it happens.
F Excellent. Your challenge is to write one short, polite email in English this week.
L Career English packs with work phrases are at english dot fast furious markets dot com.
F Thanks for listening, and see you next time.
L Bye! I'm going to attach the file. This time for real.
"""),
]
VOCAB = [
 ("formal", "p73_start", "/ˈfɔːrml/", "serious and polite"),
 ("get to the point", "p73_start", "/ɡet tə ðə pɔɪnt/", "say the main thing early"),
 ("request", "p73_ask", "/rɪˈkwest/", "asking someone to do something"),
 ("attached", "p73_attach", "/əˈtætʃt/", "added to the email"),
 ("time zone", "p73_attach", "/taɪm zoʊn/", "local time in a place"),
 ("follow up", "p73_follow", "/ˈfɑːloʊ ʌp/", "write again about it"),
 ("in advance", "p73_close", "/ɪn ədˈvæns/", "before it happens"),
 ("sign off", "p73_close", "/saɪn ɔːf/", "the last words before your name"),
]
