# FuryVocab Weekend Special: Shadow With Me, 3 real life stories
F, L = "Fury", "Leo"
SCENES = {
 "w_intro": ("ROOM", [("🎧", 460, 70, 130), ("🗣️", 690, 100, 110), ("🔁", 640, 250, 80)], "listen", "SHADOW WITH ME"),
 "w_morning": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("☀️", 460, 50, 120), ("☕", 690, 110, 110), ("🚌", 620, 250, 90)], "wave", "STORY 1"),
 "w_work": ("OFFICE", [("💻", 460, 80, 130), ("📊", 690, 100, 110), ("🤝", 640, 250, 80)], "speak", "STORY 2"),
 "w_trip": (("#E2F3FF", "#F5FBFF", "#CFD8E3"), [("✈️", 450, 60, 130), ("🏝️", 690, 100, 120), ("📸", 640, 250, 80)], "yay", "STORY 3"),
 "w_end": ("ROOM", [("🏆", 470, 70, 130), ("🔥", 690, 100, 110)], "yay", "GREAT JOB"),
}
S1 = ["I'm not really a morning person.", "My alarm goes off at six thirty, and I usually hit snooze once.",
      "Then I get up, open the curtains, and drink a big glass of water.", "While my coffee is brewing, I check the weather.",
      "I leave home at seven fifteen and take the bus to work.", "On the bus, I listen to a podcast in English.",
      "It's the best part of my morning.", "By the time I get to work, I feel awake and ready."]
S2 = ["Our team meeting starts at nine sharp.", "My manager asks everyone for a quick update.",
      "I say that the new website is almost ready.", "We just need one more week to test everything.",
      "My coworker has a great idea about the design.", "I tell her, I see your point, and I think it could work.",
      "After the meeting, I send a short email to follow up.", "It's a busy day, but a good one."]
S3 = ["Last summer, I went on a trip to the beach with two friends.", "Our flight was delayed for three hours.",
      "We were exhausted, but we tried to stay positive.", "When we finally arrived, the view was amazing.",
      "We spent the whole day swimming and eating fresh seafood.", "In the evening, we watched the sunset from the hotel.",
      "It wasn't a perfect trip, but it was a great one.", "I can't wait to go back next year."]
def story(key, title, intro, sents):
    out = [(F, intro), (L, "First, just listen to the whole story. Don't repeat yet.")]
    out += [(F if i % 2 == 0 else L, s) for i, s in enumerate(sents)]
    out.append((F, "Now round two. Repeat each sentence right after us. Copy the rhythm and the stress."))
    out += [(F if i % 2 == 0 else L, s, "pause") for i, s in enumerate(sents)]
    out.append((L, "Round three, the challenge. This time, we say only the first half. You finish the sentence."))
    for i, s in enumerate(sents[:4]):
        words = s.split(); half = " ".join(words[:max(2, len(words) // 2)])
        out.append((F if i % 2 == 0 else L, half + "...", "pause"))
        out.append((F if i % 2 == 0 else L, s))
    return (key, title, key, out)

PARTS = [
 ("intro", "Shadow With Me 🎧", "w_intro", [
  (F, "Hi everyone, welcome to a weekend special on FuryVocab. I'm Fury."),
  (L, "And I'm Leo. Today we're doing one of the most powerful speaking exercises in the world. Shadowing."),
  (F, "Shadowing means you listen to a native speaker, and repeat right after them, like their shadow."),
  (L, "It trains your pronunciation, your rhythm, and your confidence at the same time."),
  (F, "We have three short stories for you. A morning routine, a day at work, and a travel story."),
  (L, "Each story has three rounds. Round one, you just listen. Round two, you repeat every sentence. Round three, we say half, and you finish it."),
  (F, "One tip before we start. Don't whisper. Speak out loud, like you're talking to a friend."),
  (L, "And don't stop if you make a mistake. Keep going. Ready? Let's shadow."),
 ]),
 story("w_morning", "Story 1 · My Morning Routine ☀️", "Story one. My morning routine. Easy level.", S1),
 story("w_work", "Story 2 · A Day at Work 💼", "Story two. A day at work. Medium level.", S2),
 story("w_trip", "Story 3 · A Trip to Remember ✈️", "Story three. A trip to remember. This one uses the past tense.", S3),
 ("end", "Great Job! 🏆", "w_end", [
  (F, "You did it! Three stories, three rounds each. That's a real workout for your mouth."),
  (L, "How did round three feel? Finishing sentences from memory is hard, and that's exactly why it works."),
  (F, "Here's our tip. Do this video three times this week. You'll notice the words come out faster every time."),
  (L, "Tell us in the comments which story was easiest, and which was hardest."),
  (F, "If you want more shadowing, our website has longer shadowing passages on work, travel, health and more."),
  (L, "Visit english dot fast furious markets dot com, and shadow a new passage every morning."),
  (F, "Thanks for shadowing with FuryVocab. Subscribe for a new lesson every day."),
  (L, "Keep speaking. See you next time!"),
  (F, "Bye!"),
 ]),
]
VOCAB = [
 ("morning person", "w_morning", "/ˈmɔːrnɪŋ ˈpɝːsən/", "someone who loves mornings"),
 ("hit snooze", "w_morning", "/hɪt snuːz/", "sleep a few more minutes"),
 ("brewing", "w_morning", "/ˈbruːɪŋ/", "being made, for coffee or tea"),
 ("nine sharp", "w_work", "/naɪn ʃɑːrp/", "exactly at nine"),
 ("update", "w_work", "/ˈʌpdeɪt/", "the newest information"),
 ("i see your point", "w_work", "/aɪ siː jʊr pɔɪnt/", "I understand your idea"),
 ("follow up", "w_work", "/ˈfɑːloʊ ʌp/", "contact again after something"),
 ("delayed", "w_trip", "/dɪˈleɪd/", "later than planned"),
 ("exhausted", "w_trip", "/ɪɡˈzɔːstɪd/", "extremely tired"),
 ("can't wait", "w_trip", "/kænt weɪt/", "very excited for something"),
]
