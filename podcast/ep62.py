# FuryVocab Podcast Episode 62: Talk About Social Media in English (posting, followers, comments, privacy and habits)
from pk import part
SCENES = {
 "p62_hello": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("📱", 460, 80, 130), ("❤️", 690, 90, 110), ("💬", 640, 240, 90)], "wave", "SOCIAL MEDIA"),
 "p62_post": (("#FFE9F4", "#FFF7FB", "#E8D3BE"), [("📸", 460, 80, 130), ("✍️", 690, 100, 110), ("#️⃣", 640, 240, 90)], "speak", "POSTING"),
 "p62_follow": (("#E2F3FF", "#F5FBFF", "#CFD8E3"), [("👥", 460, 80, 130), ("📈", 690, 100, 110), ("🔔", 640, 240, 90)], "point", "FOLLOWERS"),
 "p62_comment": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("💬", 460, 80, 130), ("👍", 690, 100, 110), ("🙂", 640, 240, 90)], "yay", "COMMENTS AND LIKES"),
 "p62_privacy": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("🔒", 460, 80, 130), ("🕵️", 690, 100, 110), ("⚙️", 640, 240, 90)], "think", "PRIVACY"),
 "p62_habit": (("#FFEBDD", "#FFF7F1", "#E2C2A2"), [("⏰", 460, 80, 130), ("😴", 690, 100, 110), ("📵", 640, 240, 90)], "oops", "SCREEN HABITS"),
}
PARTS = [
 part("intro", "Welcome to the FuryVocab Podcast 🎙️", "p62_hello", """
F Hi everyone, welcome to the FuryVocab podcast. I'm Fury.
L And I'm Leo. I have six followers. Four are my cousins.
F Today we talk about social media in English.
L Posting, followers, comments, privacy and habits.
F These words are everywhere, in work and in daily life.
L You can use them with friends, teachers and colleagues.
F Many are verbs and nouns with the same form, like post and share.
L When you hear your turn, pause and speak.
F Let's check our feeds.
"""),
 part("post", "Part 1 · Posting 📸", "p62_post", """
F First, how to talk about posting.
L I posted a photo of my breakfast this morning.
F Posted is the past of post. It means put online.
L I often share short videos with my friends.
F Share means show something to other people.
L I upload pictures from my trip every weekend.
F Upload means send a file to the internet.
L I write a caption for every photo.
F A caption is a short text under a picture.
L I add a few hashtags, but not too many.
F Hashtag means a word with a hash sign to find a topic.
L I took a selfie, but I deleted it.
F Deleted means removed.
L Your turn. Say what you posted last week. Last week I posted. |p
F Great. Now say how often you share. I share. |p
L Clear and relaxed. Your feed is ready.
"""),
 part("follow", "Part 2 · Followers and Reach 👥", "p62_follow", """
F Now let's talk about followers.
L I follow a lot of travel pages.
F Follow means subscribe to see someone's posts.
L She has over ten thousand followers.
F Followers are people who follow your page.
L I'm trying to grow my audience.
F Grow means get bigger.
L Her video went viral last night.
F Went viral means spread very fast online.
L Everyone was sharing it in a few hours.
F An influencer is someone with many followers who shapes opinions.
L I don't want to be an influencer. I want to be a good teacher.
F Engagement means likes, comments and shares together.
L To get more followers, post often and be honest.
F Your turn. Say who you follow and why. I follow. |p
L Good. Your reach is growing.
"""),
 part("comment", "Part 3 · Comments and Likes 💬", "p62_comment", """
F People react to posts in different ways.
L I liked your photo. It's beautiful.
F Liked is a simple and kind reaction.
L I left a comment under his video.
F Left a comment means wrote one.
L Thanks for sharing, this is really helpful.
F A comment like that makes people smile.
L Sometimes people write rude comments.
F Rude means not polite.
L You can ignore them, or you can report them.
F Report means tell the platform about a problem.
L You can also block someone.
F Block means stop a person from contacting you.
L Remember, behind every account is a real person.
F Your turn. Write a kind comment on a friend's photo. Great photo. |p
L Warm and friendly. The internet needs this.
"""),
 part("privacy", "Part 4 · Privacy and Safety 🔒", "p62_privacy", """
F Privacy is important online.
L My account is private, so only friends can see my posts.
F Private is the opposite of public.
L I never share my address or my phone number.
F Personal information means details about who and where you are.
L I use a strong password with letters, numbers and symbols.
F A password should be long and hard to guess.
L I turn on two step login for extra safety.
F Two step login means a second code after your password.
L Be careful with strange links.
F A strange link may be a scam. A scam is a trick to steal money.
L If a message sounds too good to be true, it probably is.
F Check your settings from time to time.
L Settings means the options you can change.
F Your turn. Say one safety rule you follow. I never share. |p
L Smart and safe. Well done.
"""),
 part("habit", "Part 5 · Screen Habits 📵", "p62_habit", """
F Let's talk about time online.
L I spend about two hours a day on my phone.
F Spend time means use time for something.
L I scroll before bed, and then I can't sleep.
F Scroll means move up and down through a feed.
L I get distracted easily by notifications.
F A notification is a message that appears on your screen.
L Distracted means your attention goes elsewhere.
F I'm trying to take a break from my phone on Sundays.
L A digital break is good for your mind.
F I turn off notifications during dinner.
L I'm going to put my phone in another room tonight.
F Balance means a healthy mix of online and offline time.
L Your turn. Say one habit you want to change. I want to spend less time. |p
F Honest and healthy. Good plan.
"""),
 part("fix", "Quick Fixes 🔧", "p62_hello", """
F Let's fix some social media mistakes.
L Number one. I have many follow on my page.
F Say, I have many followers.
L Number two. I did a post yesterday.
F Better, I posted a photo yesterday.
L Number three. I am addicted with my phone.
F Say, I am addicted to my phone.
L Number four. This video is very funny, I laughed a lot of.
F Say, I laughed a lot.
L Your turn. Say one correct sentence about posting. I posted. |p
F Great. Your feed is clean.
"""),
 part("practice", "Practice · A Chat About Apps 🎧", "p62_hello", """
F Now a chat. I'm the friend. Leo asks about my account.
L Do you post often?
F Not really. I mostly watch other people's videos.
L Do you follow any language learners?
F Yes, a few. They share a new word every day.
L That's useful. Do you comment on their posts?
F Sometimes. I write thank you or ask a question.
L Do you keep your account private?
F Yes, I only accept people I know.
L Smart. I should check my settings too.
F Your turn. You're Leo. Ask about posting. |p
L Ask about privacy. |p
F Say what you're going to change. |p
L Great. You sound like a real user.
"""),
 part("recap", "Review and Quiz 📝", "p62_hello", """
F Quiz time. Answer before Leo does.
F What word means send a file to the internet? |p
L Upload.
F What does went viral mean? |p
L Spread very fast online.
F What is a short text under a picture? |p
L A caption.
F What do you do to stop a person from contacting you? |p
L Block.
F What is a trick to steal money online? |p
L A scam.
F Excellent. Your challenge is to write one English comment today.
L More everyday English is at english dot fast furious markets dot com.
F Thanks for listening, and see you next time.
L Bye! I'm going to scroll to the fridge.
"""),
]
VOCAB = [
 ("upload", "p62_post", "/ʌpˈloʊd/", "send a file online"),
 ("caption", "p62_post", "/ˈkæpʃn/", "text under a photo"),
 ("went viral", "p62_follow", "/went ˈvaɪrəl/", "spread very fast"),
 ("engagement", "p62_follow", "/ɪnˈɡeɪdʒmənt/", "likes and comments"),
 ("rude", "p62_comment", "/ruːd/", "not polite"),
 ("scam", "p62_privacy", "/skæm/", "trick to steal"),
 ("notification", "p62_habit", "/ˌnoʊtɪfɪˈkeɪʃn/", "a message alert"),
 ("scroll", "p62_habit", "/skroʊl/", "move through a feed"),
]
