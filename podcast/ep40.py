# FuryVocab Podcast Episode 40: Talk About Pets in English
from pk import part
SCENES = {
 "p40_hello": ("ROOM", [("🐕", 460, 80, 130), ("🐈", 700, 80, 120), ("🐠", 640, 240, 90)], "wave", "PETS"),
 "p40_have": ("ROOM", [("🐶", 460, 80, 130), ("🐱", 690, 100, 110), ("🐹", 640, 240, 90)], "speak", "MY PET"),
 "p40_care": ("ROOM", [("🥣", 460, 80, 130), ("🦮", 690, 100, 110), ("🛁", 640, 240, 90)], "point", "DAILY CARE"),
 "p40_act": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("🎾", 460, 80, 130), ("📦", 690, 100, 110), ("💤", 640, 240, 90)], "yay", "FUNNY HABITS"),
 "p40_vet": (("#E6FFF4", "#F6FFFB", "#CFE7DC"), [("🩺", 460, 80, 130), ("💉", 690, 100, 110), ("🐾", 640, 240, 90)], "think", "AT THE VET"),
 "p40_none": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("🌵", 460, 80, 130), ("🤔", 690, 100, 110), ("🐦", 640, 240, 90)], "oops", None),
}
PARTS = [
 part("intro", "Welcome to the FuryVocab Podcast 🎙️", "p40_hello", """
F Hi everyone, welcome to the FuryVocab podcast. I'm Fury.
L And I'm Leo. I'm owned by a very small cat.
F You mean you own a very small cat.
L No. I said it right.
F Today we talk about pets. What you have, how you care for them and the funny things they do.
L Even if you have no pet, you'll have plenty to say.
F When you hear your turn, pause and answer out loud.
L Treats are ready. Let's start.
"""),
 part("have", "Part 1 · Describing Your Pet 🐶", "p40_have", """
F Start simple. I have a dog. His name is Bean.
L We often use he or she for pets, not it.
F Then say what kind. He's a puppy. She's a rescue cat.
L A puppy is a young dog. A kitten is a young cat.
F A rescue animal came from a shelter.
L A shelter is a safe place for animals with no home.
F To take in an animal without buying it, we say adopt. We adopted her last spring.
L For looks, you can say, he has floppy ears and a fluffy tail.
F Floppy means soft and hanging down. Fluffy means soft and full of hair.
L For personality, she's playful, he's shy, they're very affectionate.
F Affectionate means showing love.
L My cat is affectionate for exactly nine seconds a day.
F Your turn. Describe a pet you know. He or she has. |p
L Adorable. I can almost see it.
"""),
 part("care", "Part 2 · Daily Care 🥣", "p40_care", """
F Pets need a routine. I feed him twice a day.
L Feed means give food.
F We take the dog for a walk every morning.
L You can also say, I walk the dog.
F You brush the fur and sometimes give a bath.
L Cats do not agree about the bath.
F The cat has a litter box. It needs to be cleaned.
L To train a pet means to teach it. We're training him to sit.
F If he does it well, give him a treat.
L A treat is a small special snack.
F When you travel, you need a pet sitter.
L A pet sitter looks after your animal while you're away.
F Look after means take care of. My neighbor looks after our fish.
L Taking care of a pet is a lot of work, and it's worth it.
F Your turn. What care does a dog need? A dog needs. |p
L Very responsible. The dog votes for you.
"""),
 part("act", "Part 3 · Funny Habits 🎾", "p40_act", """
F Now the fun part. What does your pet do?
L Use present simple for habits. My cat sleeps in the sink.
F My dog barks at the vacuum.
L He chews shoes. Chew means bite again and again.
F She scratches the sofa.
L Scratch means pull with claws.
F He wags his tail when he's happy.
L Wag means move from side to side.
F She curls up on my laptop.
L Curl up means lie in a round shape.
F You can use always to complain with a smile. He's always stealing my socks.
L Present continuous with always shows an annoying habit.
F Good grammar spotting, Leo.
L I learned it while the cat was always pushing my cup off the table.
F Your turn. Tell us one funny habit. My pet is always. |p
L I want a video of that.
"""),
 part("vet", "Part 4 · At the Vet 🩺", "p40_vet", """
F A vet is an animal doctor.
L Vet is short for veterinarian.
F At the clinic, say, my dog hasn't been eating much.
L Or, she's been limping since yesterday.
F Limp means walk with difficulty because something hurts.
L The vet may ask, has he had his shots?
F Shots are injections that protect from illness.
L You can answer, yes, he's up to date.
F Up to date means he has everything he needs now.
L If your pet is scared, say, he gets nervous at the clinic.
F And at the end, ask, is there anything I should watch for?
L Watch for means look carefully for a sign.
F Your turn. Your cat is not eating. Tell the vet. My cat. |p
L Clear and calm. The cat is still not impressed.
"""),
 part("none", "Part 5 · No Pet? No Problem 🌵", "p40_none", """
F Not everyone has an animal, and that's fine.
L You can say, I don't have any pets at the moment.
F Or give a reason. My flat doesn't allow them.
L Allow means say yes to something.
F I'm allergic to cats is very useful too.
L Or, I'd love one, but I'm out all day.
F Then add a wish. If I could have any pet, I'd choose a turtle.
L If I could, then I'd. That's for imagination.
F Why a turtle?
L It would never ask me to run.
F You can also ask others. Are you a dog person or a cat person?
L That question starts a very long friendly fight.
F Your turn. Finish this. If I could have any pet, I'd. |p
L Great choice. Please send it a hello from me.
"""),
 part("fix", "Quick Fixes 🔧", "p40_act", """
F Three quick fixes for pet talk.
L First. My dog is very funny to play.
F Say, it's really fun to play with my dog.
L Don't forget with.
F Second. I have a cat since two years.
L Say, I've had a cat for two years.
F Use for with a length of time, and since with a starting point.
L Third. He likes to eat very much fish.
F Say, he really likes eating fish.
L Or, he loves fish.
F Your turn. How long have you known your favorite animal friend? I've known. |p
L Excellent. Two years, two weeks, any answer works.
"""),
 part("practice", "Practice · A Chat in the Park 🐾", "p40_act", """
F Listen to a whole chat. Leo meets me with a small dog.
L What a cute dog! What's her name?
F This is Pepper. We adopted her last spring.
L She has such floppy ears. How old is she?
F About two. She's very playful.
L Does she have any funny habits?
F She's always hiding my left shoe.
L Only the left one?
F Only the left. Do you have any pets?
L I have a cat. Well, the cat has me.
F Who looks after it when you travel?
L My neighbor. She's up to date on all his snacks.
F Your turn. Ask two questions about a pet. |p
L Now describe a pet in two sentences. |p
F And say why you do or don't want one. |p
L Lovely conversation. Pepper approves.
"""),
 part("recap", "Review and Quiz 📝", "p40_hello", """
F Quiz time. Answer before Leo does.
F What is a young dog called? |p
L A puppy.
F What means take an animal in and make it part of your family? |p
L Adopt.
F What means take care of? |p
L Look after.
F What does a happy dog do with its tail? |p
L It wags it.
F And who is an animal doctor? |p
L A vet.
F Super work. Today, describe an animal you saw, in three sentences.
L Keep practicing at english dot fast furious markets dot com.
F Thanks for listening, and see you next time.
L Bye! My owner is calling.
"""),
]
VOCAB = [
 ("shelter", "p40_have", "/ˈʃeltər/", "safe place for animals"),
 ("adopt", "p40_have", "/əˈdɑːpt/", "make an animal your family"),
 ("affectionate", "p40_have", "/əˈfekʃənət/", "showing love"),
 ("pet sitter", "p40_care", "/pet ˈsɪtər/", "looks after your animal"),
 ("look after", "p40_care", "/lʊk ˈæftər/", "take care of"),
 ("wags", "p40_act", "/wæɡz/", "moves the tail side to side"),
 ("curls up", "p40_act", "/kɜːrlz ʌp/", "lies in a round shape"),
 ("limping", "p40_vet", "/ˈlɪmpɪŋ/", "walking with pain"),
 ("up to date", "p40_vet", "/ʌp tə deɪt/", "has what is needed now"),
]
