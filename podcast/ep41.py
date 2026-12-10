# FuryVocab Podcast Episode 41: Talk About Music in English
from pk import part
SCENES = {
 "p41_hello": ("ROOM", [("🎧", 460, 80, 130), ("🎵", 700, 80, 120), ("🎸", 640, 240, 90)], "listen", "MUSIC TALK"),
 "p41_taste": ("ROOM", [("🎶", 460, 80, 130), ("❤️", 690, 100, 110), ("🙉", 640, 240, 90)], "yay", "MY TASTE"),
 "p41_when": (("#E2F3FF", "#F5FBFF", "#CFD8E3"), [("🚌", 460, 80, 130), ("🍳", 690, 100, 110), ("🏃", 640, 240, 90)], "speak", "WHEN I LISTEN"),
 "p41_play": (("#FFF1E0", "#FFF9F2", "#E8C9A8"), [("🎹", 460, 80, 130), ("🥁", 690, 100, 110), ("🎤", 640, 240, 90)], "point", "PLAY AND SING"),
 "p41_live": (("#2B3A67", "#45578F", "#3A4570"), [("🎫", 460, 80, 130), ("🎆", 690, 100, 110), ("🙌", 640, 240, 90)], "yay", "LIVE SHOWS"),
 "p41_mem": (("#FFF0F6", "#FFF8FB", "#E8D3BE"), [("📻", 460, 80, 130), ("🕰️", 690, 100, 110), ("🥲", 640, 240, 90)], "think", None),
}
PARTS = [
 part("intro", "Welcome to the FuryVocab Podcast 🎙️", "p41_hello", """
F Hi everyone, welcome to the FuryVocab podcast. I'm Fury.
L And I'm Leo, the world's most confident shower singer.
F Confident is one word for it.
L The neighbors have other words.
F Today we talk about music. What you like, when you listen, playing, concerts and memories.
L You don't need to know about music theory. I don't.
F When you hear your turn, pause and answer out loud.
L Press play.
"""),
 part("taste", "Part 1 · Your Taste 🎶", "p41_taste", """
F The classic question is, what kind of music are you into?
L Into means interested in. I'm really into jazz.
F You can answer, I mostly listen to pop, or, I like a bit of everything.
L A bit of everything means many types.
F For something you love, say, I can't get enough of this band.
L And for something you don't, say, it's not really my thing.
F That's polite. Not my thing is much softer than I hate it.
L A genre is a type of music, like rock or folk.
F A song's words are the lyrics.
L And the tune you can hum is the melody.
F The rhythm is the beat you tap your foot to.
L If a song stays in your head all day, it's catchy.
F You can also say, I've had this song stuck in my head.
L Mine has been there since Tuesday. Please help.
F Your turn. What are you into? I'm really into. |p
L Great taste. I'm saying that to everyone, but still.
"""),
 part("when", "Part 2 · When You Listen 🚌", "p41_when", """
F Next, talk about your habits. I listen to music on my way to work.
L On my way means while traveling there.
F While I cook, I put on something upbeat.
L Upbeat means happy and fast. Put on means start playing.
F When I study, I need something calm, without words.
L Instrumental music has no singing.
F To relax, I like to wind down with soft piano.
L Wind down means become calm at the end of the day.
F For exercise, I need something that pumps me up.
L Pump up means give energy.
F Do you use a playlist?
L A playlist is a list of songs. I have one called Monday survival.
F Do you shuffle it?
L Shuffle means play in random order. Always.
F Your turn. When do you listen? I usually listen when. |p
L Nice routine. Music makes dishes shorter.
"""),
 part("play", "Part 3 · Playing and Singing 🎹", "p41_play", """
F Do you play an instrument?
L You can say, I play the piano, or, I'm learning the guitar.
F We usually say play the with instruments.
L I used to play the drums.
F Used to shows something true in the past, but not now.
L The neighbors voted.
F To practice means do it again and again to improve.
L I can't read music, I play by ear.
F Play by ear means play after listening, without written notes.
L And singing?
F Say, I sing along in the car. Sing along means sing with the recording.
L If you're not very good, say, I'm a bit out of tune.
F Out of tune means the notes are not right. And in tune is correct.
L My shower is very forgiving.
F Your turn. Do you play or sing? Try. I used to, or I'm learning to. |p
L Wonderful. Keep practicing, quietly at first.
"""),
 part("live", "Part 4 · Concerts and Shows 🎫", "p41_live", """
F Live music is a great story topic. Have you ever been to a concert?
L A concert is a music show. A gig is a smaller, casual one.
F You can say, I saw them live last summer.
L Live here rhymes with five.
F The crowd was amazing. Everyone was singing along.
L A crowd is a big group of people.
F Tickets sold out in an hour.
L Sold out means no tickets left.
F The opening act played first.
L That's the band before the main one.
F At the end, the crowd shouted for an encore.
L An encore is one more song after the show seems finished.
F If it was great, say, it was the best night, I lost my voice.
L I lost my voice at a show once. My friends enjoyed the silence.
F Your turn. Describe a show or a performance you saw. I saw. |p
L I wish I'd been there.
"""),
 part("mem", "Part 5 · Songs and Memories 📻", "p41_mem", """
F Music brings back memories.
L Bring back means make you remember.
F This song takes me back to my school days.
L Takes me back means I feel I'm there again.
F It reminds me of long car trips with my family.
L Remind me of means makes me think of.
F You can also say, whenever I hear it, I want to dance.
L Or cry in a pleasant way.
F And to ask someone, is there a song that means a lot to you?
L That question opens a real conversation.
F Then listen and react. Oh, that's lovely. I haven't heard it in ages.
L In ages means for a very long time.
F Your turn. Finish this. This song reminds me of. |p
L Thank you for sharing. I felt that.
"""),
 part("fix", "Quick Fixes 🔧", "p41_when", """
F Let's repair some music sentences.
L I like hear music.
F Say, I like listening to music.
L Listen is what you do on purpose, and it takes to.
F Next. I'm listening this song since morning.
L Say, I've been listening to this song since this morning.
F Next. The concert was very excited.
L The concert was exciting, and I was excited.
F The ing form describes the thing. The ed form describes the feeling.
L I was boring is a sad thing to say about yourself.
F Your turn. Say how a song makes you feel. This song is. |p
L And you're feeling it. Lovely.
"""),
 part("practice", "Practice · A Music Chat 🎵", "p41_taste", """
F Now listen to a chat. Leo hears me humming.
L That's catchy. What are you humming?
F An old folk song. My grandmother used to sing it.
L That's lovely. What kind of music are you into?
F A bit of everything, but mostly folk and soul. You?
L I'm really into jazz at the moment.
F Do you play anything?
L I'm learning the saxophone.
F How's it going?
L I'm a bit out of tune, but I'm enjoying it.
F There's a jazz gig on Friday. Do you want to come?
L I'd love to. Are there tickets left?
F I'll check before they sell out.
F Your turn. Say what you're into. |p
L Ask if your friend plays anything. |p
F Then invite them to a show. |p
L That was smooth. Like jazz.
"""),
 part("recap", "Review and Quiz 📝", "p41_hello", """
F Quiz time. Answer before Leo does.
F What are the words of a song called? |p
L The lyrics.
F How do you politely say you don't like something? |p
L It's not really my thing.
F What means play without written notes? |p
L Play by ear.
F What's one more song at the end of a show? |p
L An encore.
F And what means makes me think of? |p
L Reminds me of.
F Lovely. Today, tell a friend about a song you can't stop playing.
L Hear more real English at english dot fast furious markets dot com.
F Thanks for listening, and see you next time.
L Bye! I'll be in the shower, rehearsing.
"""),
]
VOCAB = [
 ("into", "p41_taste", "/ˈɪntuː/", "interested in"),
 ("lyrics", "p41_taste", "/ˈlɪrɪks/", "words of a song"),
 ("catchy", "p41_taste", "/ˈkætʃi/", "stays in your head"),
 ("wind down", "p41_when", "/waɪnd daʊn/", "become calm"),
 ("shuffle", "p41_when", "/ˈʃʌfəl/", "play in random order"),
 ("by ear", "p41_play", "/baɪ ɪr/", "without written notes"),
 ("out of tune", "p41_play", "/aʊt əv tuːn/", "notes are not right"),
 ("sold out", "p41_live", "/soʊld aʊt/", "no tickets left"),
 ("encore", "p41_live", "/ˈɑːnkɔːr/", "one more song"),
 ("reminds me of", "p41_mem", "/rɪˈmaɪndz miː əv/", "makes me think of"),
]
