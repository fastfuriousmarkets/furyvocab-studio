# FuryVocab Podcast Episode 54: Describe Your Weekend in English (plans, activities, past stories, feelings, Monday chat)
from pk import part
SCENES = {
 "p54_hello": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("🎧", 460, 80, 130), ("🛋️", 690, 90, 110), ("😎", 640, 240, 90)], "wave", "MY WEEKEND"),
 "p54_plan": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("🗓️", 460, 80, 130), ("🎒", 690, 100, 110), ("🌤️", 640, 240, 90)], "speak", "WEEKEND PLANS"),
 "p54_did": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("🚴", 460, 80, 130), ("🛍️", 690, 100, 110), ("🍕", 640, 240, 90)], "yay", "WHAT I DID"),
 "p54_feel": (("#E2F3FF", "#F5FBFF", "#CFD8E3"), [("😊", 460, 80, 130), ("😴", 690, 100, 110), ("🎬", 640, 240, 90)], "think", "HOW IT WENT"),
 "p54_mon": (("#FFEBDD", "#FFF7F1", "#E2C2A2"), [("☕", 460, 80, 130), ("💼", 690, 100, 110), ("😩", 640, 240, 90)], "oops", "MONDAY CHAT"),
}
PARTS = [
 part("intro", "Welcome to the FuryVocab Podcast 🎙️", "p54_hello", """
F Hi everyone, welcome to the FuryVocab podcast. I'm Fury.
L And I'm Leo. My weekend was a long meeting with my sofa.
F Today we practice talking about the weekend.
L Plans before it starts, and stories after it ends.
F It's one of the most common questions in English.
L Every Monday and every Friday.
F You'll learn to talk about plans, activities, feelings and tomorrow.
L When you hear your turn, pause and speak.
F Slippers on. Let's begin.
"""),
 part("plan", "Part 1 · Weekend Plans 🗓️", "p54_plan", """
F On Friday people ask, any plans for the weekend?
L Nothing special. I'm just going to relax.
F I'm going to visit my grandparents.
L Going to is for plans you already made.
F I might go hiking if the weather is nice.
L Might means maybe.
F We're thinking of trying that new cafe.
L Thinking of means you're considering it.
F I haven't decided yet.
L Decide means choose.
F Do you want to join us? is a friendly invitation.
L Say, I'd love to, or, sorry, I already have plans.
F Your turn. Say one plan for this weekend. This weekend I'm going to. |p
L Nice. Now you must do it.
"""),
 part("did", "Part 2 · What I Did 🚴", "p54_did", """
F On Monday we use the past tense.
L I went to the market and bought fresh fruit.
F Went and bought are irregular. Went is go, bought is buy.
L I met some friends for brunch.
F Brunch is breakfast and lunch together.
L We watched a movie and ate way too much popcorn.
F Way too much means far too much.
L I spent most of Sunday cleaning the house.
F Spent time doing something is a useful pattern.
L I did some laundry and cooked for the week.
F Cooked for the week means prepared meals in advance.
L I stayed in and read a book.
F Stayed in means did not go out.
L Your turn. Tell us one thing you did last weekend. Last weekend I. |p
F Great. Past tense is alive.
"""),
 part("feel", "Part 3 · How It Went 😊", "p54_feel", """
F Next, say how it felt.
L It was really relaxing.
F It was so much fun.
L It was a bit boring, to be honest.
F To be honest is a gentle way to say the truth.
L I'm exhausted.
F Exhausted means very, very tired.
L It was packed. The beach was packed.
F Packed means full of people.
L It was a lovely surprise.
F We had a blast.
L Have a blast means enjoy a lot.
F Your turn. Describe your weekend in one sentence. It was. |p
L Wonderful. Sentences are growing.
"""),
 part("mon", "Part 4 · Monday Morning Chat ☕", "p54_mon", """
F Now a Monday chat at work.
L Hi! Did you have a good weekend?
F Yes, thanks. I went to the lake. How about you?
L I just stayed home. I needed the rest.
F I know the feeling. Mondays are tough.
L Tough means hard.
F Back to reality.
L Back to reality means the fun time is over.
F At least it's almost Friday. Well, in five days.
L Don't say that out loud.
F Your turn. Ask someone about their weekend and answer. Did you. |p
L Good. Monday feels softer.
"""),
 part("extra", "Part 5 · Weekend Words 🌟", "p54_plan", """
F Let's add some extra words.
L A day trip is a trip that ends on the same day.
F A getaway is a short holiday.
L A lazy day is a day without plans.
F Errands are small jobs, like going to the bank.
L Run errands means do those small jobs.
F A long weekend has an extra day off.
L And a weekend warrior is someone who is very active on Saturday and Sunday.
F Your turn. Say what kind of weekend you like. I like. |p
L Excellent. We're twins.
"""),
 part("fix", "Quick Fixes 🔧", "p54_hello", """
F Let's fix some weekend mistakes.
L Number one. I did a picnic with my family.
F Say, I had a picnic.
L Number two. I stayed at home the whole day.
F That's okay, but I stayed home is more natural.
L Number three. I went to shopping.
F Say, I went shopping. No to.
L Your turn. Say, I went shopping and I had a. |p
F Great.
"""),
 part("practice", "Practice · A Full Chat 🎧", "p54_hello", """
F Now a full chat. I ask. Leo answers.
F Hi Leo, did you have a good weekend?
L Yes, it was great. I went to the beach with my cousins.
F Oh nice. Was it crowded?
L It was packed, but we had a blast.
F What did you do there?
L We swam, ate fish and played football.
F Sounds like a perfect weekend.
F Your turn. I'll ask, and you answer. What did you do on Saturday? |p
L And on Sunday? |p
F How was it? |p
L Perfect. Now you can talk about any weekend.
"""),
 part("recap", "Review and Quiz 📝", "p54_hello", """
F Quiz time. Answer before Leo does.
F What does might mean? |p
L Maybe.
F What means very, very tired? |p
L Exhausted.
F What means full of people? |p
L Packed.
F What means did not go out? |p
L Stayed in.
F What's the past of go? |p
L Went.
F Great. Your challenge is to tell one person about your weekend in English.
L Weekend topics and more are at english dot fast furious markets dot com.
F Thanks for listening, and see you next time.
L Bye! I'm going to see my sofa.
"""),
]
VOCAB = [
 ("might", "p54_plan", "/maɪt/", "maybe"),
 ("brunch", "p54_did", "/brʌntʃ/", "breakfast and lunch"),
 ("stay in", "p54_did", "/steɪ ɪn/", "not go out"),
 ("exhausted", "p54_feel", "/ɪɡˈzɔːstɪd/", "very tired"),
 ("packed", "p54_feel", "/pækt/", "full of people"),
 ("have a blast", "p54_feel", "/hæv ə blæst/", "enjoy a lot"),
 ("errands", "p54_plan", "/ˈerəndz/", "small jobs"),
 ("getaway", "p54_plan", "/ˈɡetəweɪ/", "short holiday"),
]
