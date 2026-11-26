# FuryVocab Weekend Special: Guess the Food, an English vocabulary quiz game with clues (play along out loud)
F, L = "Fury", "Leo"
GAME = ("#FFF0F6", "#FFF8FB", "#E8D3BE")
SCENES = {
 "q29_intro": (GAME, [("🎮", 450, 70, 140), ("❓", 690, 80, 120), ("🍽️", 640, 250, 80)], "wave", "GUESS THE FOOD"),
 "q29_rules": ("ROOM", [("📜", 460, 80, 130), ("⏸️", 690, 100, 110), ("🏆", 640, 250, 80)], "point", "HOW TO PLAY"),
 "q29_r1": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("🍉", 460, 80, 130), ("🍍", 690, 100, 110), ("🥕", 640, 250, 80)], "think", "ROUND 1"),
 "q29_r2": (("#FFEBDD", "#FFF7F1", "#E2C2A2"), [("🍯", 460, 80, 130), ("🧀", 690, 100, 110), ("🌶️", 640, 250, 80)], "point", "ROUND 2"),
 "q29_r3": (("#E6F4FF", "#F6FBFF", "#D6CFC4"), [("🗣️", 460, 80, 130), ("🍽️", 690, 100, 110), ("💬", 640, 250, 80)], "speak", "ROUND 3"),
 "q29_final": (GAME, [("⚡", 460, 80, 130), ("⏱️", 690, 100, 110), ("🔥", 640, 250, 80)], "warn", "FAST ROUND"),
 "q29_end": (GAME, [("🏆", 470, 60, 140), ("🎉", 690, 90, 110), ("⭐", 640, 250, 80)], "yay", "WELL PLAYED"),
}

def clue(n, clues, answer, extra):
    """One question: three clues, a pause to guess, then the answer and one useful extra line."""
    out = [(F, f"Question {n}. Clue one. {clues[0]}"), (L, f"Clue two. {clues[1]}"), (F, f"Clue three. {clues[2]} What is it?", "pause"),
           (L, f"The answer is {answer}."), (F, extra)]
    return out

PARTS = [
 ("intro", "Welcome to Guess the Food 🎮", "q29_intro", [
  (F, "Hi everyone, welcome to a weekend special on FuryVocab. I'm Fury, and today we're playing a game."),
  (L, "And I'm Leo, your very competitive co host. Fury, I warn you, I've been eating all week to prepare for this."),
  (F, "Ha! That's dedication. This whole week on the channel has been about food, so today we test what you know."),
  (L, "It's called Guess the Food. We give you clues in English, and you guess the food, out loud, before we say the answer."),
  (F, "It's great listening practice, because you have to understand descriptions, not just single words."),
  (L, "And it's great speaking practice, because you say the answer out loud. Yes, even if you're on the bus."),
  (F, "Whisper if you need to. There are four rounds, and at the end you count your points."),
  (L, "Get a pen and paper, or just count on your fingers. Let's hear the rules."),
 ]),
 ("rules", "How to Play 📜", "q29_rules", [
  (F, "The rules are simple. In rounds one and two, you hear three clues. After the third clue, you hear a short pause."),
  (L, "In the pause, say your answer out loud. Then we tell you the answer. One point for every correct answer."),
  (F, "If you guess after clue one, that's amazing, give yourself an extra point."),
  (L, "Round three is different. We say a food phrase, and you guess what it means."),
  (F, "And round four is the fast round. Short questions, quick answers, no time to think."),
  (L, "Twenty questions in total. If you get fifteen or more, you're a food English champion."),
  (F, "One tip before we start. Listen for the key words in each clue, like color, shape, taste and where it grows."),
  (L, "Those are the words people use to describe food in real life too. Okay, let's go. Round one!"),
 ]),
 ("r1", "Round 1 · Fruit and Vegetables 🍉", "q29_r1",
  clue(1, ["It's very big and round, and it's green on the outside.", "Inside, it's red and very juicy, with small black seeds.", "People love it on hot summer days."],
       "watermelon", "Watermelon. Notice the word juicy. It means full of liquid. A juicy watermelon, a juicy orange.") +
  clue(2, ["It's yellow and long.", "You peel it before you eat it, and monkeys love it in cartoons.", "It's a great snack before the gym."],
       "a banana", "A banana. Notice peel, the verb for taking the skin off. You peel a banana.") +
  clue(3, ["It's orange and long, and it grows under the ground.", "Rabbits in cartoons always eat it.", "People say it's good for your eyes."],
       "a carrot", "A carrot. Under the ground is a great phrase. Carrots grow under the ground.") +
  clue(4, ["It's brown and spiky on the outside, with green leaves on top.", "Inside it's yellow, sweet and a bit sour.", "Some people love it on pizza, and some people hate it on pizza."],
       "a pineapple", "A pineapple. And spiky means covered in sharp points. Is pineapple on pizza a yes or a no for you?") +
  clue(5, ["It's small and red, and it grows on a bush.", "It has tiny seeds on the outside, not inside.", "People often eat it with cream or chocolate."],
       "a strawberry", "A strawberry. Seeds on the outside is the big clue. A strawberry is the only common fruit like that.") +
  [(L, "End of round one. How many points do you have? Say your score out loud. I have.", "pause"),
   (F, "If you got four or five, great job. Let's move on to round two.")]),
 ("r2", "Round 2 · In the Kitchen 🍯", "q29_r2",
  clue(6, ["It's sweet and sticky, and it's gold in color.", "Bees make it.", "People put it in tea when they have a sore throat."],
       "honey", "Honey. Sticky means it stays on your fingers. Honey is sticky.") +
  clue(7, ["It's made from milk.", "It can be yellow, white or even blue, and some kinds smell very strong.", "Mice love it in cartoons."],
       "cheese", "Cheese. And remember, cheese is uncountable. We say some cheese, a piece of cheese, a slice of cheese.") +
  clue(8, ["It's small and white, and it grows in water in big fields.", "Half the people in the world eat it every day.", "You can fry it, steam it or make it into sushi."],
       "rice", "Rice. Steam means cook with hot water vapor. Steamed rice is soft and fluffy.") +
  clue(9, ["It's small, red or green, and it's long and thin.", "Even a tiny piece can make your mouth feel like it's on fire.", "Some people drink milk to stop the burning."],
       "a chili", "A chili, or a chili pepper. And the adjective is spicy. Chili makes food spicy.") +
  clue(10, ["It comes from a chicken.", "It has a hard shell, and inside it's white and yellow.", "You can boil it, fry it or scramble it."],
       "an egg", "An egg. Scramble means mix it in a pan while it cooks. Scrambled eggs are a classic breakfast.") +
  [(L, "End of round two. Add your points from rounds one and two. My total is.", "pause"),
   (F, "Eight or more is excellent. Now something different. Round three is about phrases.")]),
 ("r3", "Round 3 · What Does It Mean? 🗣️", "q29_r3", [
  (F, "In this round, we say a food phrase people use in real life. You guess what it means. Ready?"),
  (L, "Question eleven. Your friend looks at the menu and says, I could eat a horse. What does she mean?", "pause"),
  (F, "She means she's very, very hungry. Nobody eats a horse, don't worry. I could eat a horse means I'm starving."),
  (L, "Question twelve. At a party, your friend says, help yourself. What should you do?", "pause"),
  (F, "Take some food or drink. You don't need to ask. Help yourself means please take what you want."),
  (L, "Question thirteen. A waiter puts down your plate and says, enjoy! What can you answer?", "pause"),
  (F, "A simple thank you is perfect. Or, thanks, it looks amazing. Enjoy is short for enjoy your meal."),
  (L, "Question fourteen. Your friend says, pad thai is my go to dish. What does she mean?", "pause"),
  (F, "It's the dish she always chooses, her safe favorite. My go to dish means the one I order again and again."),
  (L, "Question fifteen. The chef says, this soup is to die for. Is that good or bad?", "pause"),
  (F, "Very good! To die for means it's so delicious, it's amazing. Don't worry, nobody is in danger."),
  (L, "End of round three. Add your points. My total now is.", "pause"),
  (F, "Twelve or more, you're doing really well. Now the hardest part. The fast round."),
 ]),
 ("final", "Round 4 · The Fast Round ⚡", "q29_final", [
  (L, "Fast round! Short questions, say the answer as fast as you can. Question sixteen. What do you call the first meal of the day?", "pause"),
  (F, "Breakfast."),
  (L, "Question seventeen. Cold, sweet and frozen, in a cone. What is it?", "pause"),
  (F, "Ice cream."),
  (L, "Question eighteen. Long and thin, you eat it with chopsticks or a fork, often in soup.", "pause"),
  (F, "Noodles."),
  (L, "Question nineteen. The opposite of sweet, it's the taste of coffee with no sugar.", "pause"),
  (F, "Bitter."),
  (L, "Question twenty. The white powder you put in a cake to make it sweet.", "pause"),
  (F, "Sugar. And that's the end of the game!"),
 ]),
 ("end", "Final Score 🏆", "q29_end", [
  (L, "Okay, everyone. Count your total points. Remember, twenty questions, plus extra points for very fast guesses.", "pause"),
  (F, "If you got fifteen or more, you're a food English champion. Ten to fourteen, very good. Under ten, play again tomorrow, and you'll see a big difference."),
  (L, "My score was seventeen. Fury, you knew all the answers, so you don't count."),
  (F, "Ha, fair. Let's review the useful words from the game. Juicy, peel, under the ground, spiky, seeds."),
  (L, "Sticky, a slice of cheese, steamed, spicy, scrambled."),
  (F, "And the phrases. I could eat a horse, help yourself, enjoy, my go to dish, and to die for."),
  (L, "Here's your challenge. Choose one food in your kitchen and describe it in three clues, like we did today."),
  (F, "Then write your three clues in the comments, and other people will guess. We'll guess too!"),
  (L, "If you want more practice, visit english dot fast furious markets dot com. You'll find shadowing passages about food, IPA sounds with real audio, and smart review."),
  (F, "And tomorrow we have another weekend special. A story about the best meal of my life, and you'll tell your own story too."),
  (L, "Thanks for playing Guess the Food with us. See you tomorrow!"),
  (F, "Bye everyone!"),
 ]),
]
VOCAB = [
 ("juicy", "q29_r1", "/ˈdʒuːsi/", "full of liquid"),
 ("peel", "q29_r1", "/piːl/", "take the skin off"),
 ("spiky", "q29_r1", "/ˈspaɪki/", "covered in sharp points"),
 ("seeds", "q29_r1", "/siːdz/", "the small hard parts a plant grows from"),
 ("sticky", "q29_r2", "/ˈstɪki/", "stays on your fingers"),
 ("steamed", "q29_r2", "/stiːmd/", "cooked with hot water vapor"),
 ("scrambled", "q29_r2", "/ˈskræmbəld/", "mixed in a pan while cooking"),
 ("I could eat a horse", "q29_r3", "/aɪ kʊd iːt ə hɔːrs/", "I'm very hungry"),
 ("help yourself", "q29_r3", "/help jɚˈself/", "please take what you want"),
 ("go to dish", "q29_r3", "/ˈɡoʊ tuː dɪʃ/", "the dish you always choose"),
 ("to die for", "q29_r3", "/tə daɪ fɔːr/", "extremely good"),
]
