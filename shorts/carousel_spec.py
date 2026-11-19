CTA = ["💾 Save this for later", "🔁 Share with a friend who needs it", "🔗 Practice: link in bio"]
CAROUSELS = {
"c17_smalltalk": dict(a="SMALL TALK", b="CHEAT SHEET", sub="5 phrases that sound natural 💬", bg="blue", pose="wave",
  items=[
   dict(scene="s_hello", label="When someone says How's it going?", bad="I'm fine, thank you. And you?", say="Pretty good, thanks. How about you?", keys=["How about you"], ipa="/haʊ əˈbaʊt juː/", mean="always throw the question back"),
   dict(scene="s_weather", label="Weather opener", say="Beautiful day today, isn't it?", keys=["isn't it"], ipa="/ˈɪzənt ɪt/", mean="a tag question invites agreement", ex="I know, right? Finally some sun!"),
   dict(scene="s_weekend", label="Monday at work", bad="Fine.", say="It was great! I tried a new café.", keys=["It was great"], mean="add one detail to keep it going"),
   dict(scene="s_question", label="Keep it going", say="What do you like most about your job?", keys=["What do you like most"], mean="open questions start conversations", ex="No way, me too! (common ground)"),
   dict(scene="s_exit", label="Leave politely", say="Great talking to you. Let's catch up later!", keys=["catch up"], ipa="/kætʃ ʌp/", mean="talk again and share news"),
  ], end_a="SAY ONE", end_b="TODAY!", cta=CTA),
"c19_refund": dict(a="REFUND", b="RETURN OR EXCHANGE?", sub="Shopping English 🛍️", bg="pink", pose="think",
  items=[
   dict(scene="sh_return", label="RETURN", labc="#FFE3F2", say="I'd like to return this.", keys=["return"], ipa="/rɪˈtɝːn/", mean="bring the item back to the store", ex="It doesn't fit. I'd like to return it."),
   dict(scene="sh_pay", label="REFUND", labc="#D9F7E3", say="Could I get a refund?", keys=["refund"], ipa="/ˈriːfʌnd/", mean="get your money back", ex="The refund takes 5 to 7 days."),
   dict(scene="sh_size", label="EXCHANGE", labc="#E2F3FF", say="Could I exchange it for a large?", keys=["exchange"], ipa="/ɪksˈtʃeɪndʒ/", mean="swap it for a different item"),
   dict(scene="sh_return", label="Ask before you buy", say="What's your return policy?", keys=["return policy"], ipa="/rɪˈtɝːn ˈpɑːləsi/", mean="the store's rules for returns", ex="30 days with a receipt."),
   dict(scene="sh_store", label="Watch out", say="We only give store credit.", keys=["store credit"], ipa="/stɔːr ˈkredɪt/", mean="money you can only spend in that store"),
  ], end_a="QUIZ:", end_b="MONEY BACK = ?", cta=["💬 Comment your answer", "💾 Save for your next shopping trip", "🔗 Practice: link in bio"]),
"c21_city": dict(a="TRAVEL", b="ENGLISH", sub="6 phrases to survive a US city ✈️", bg="green", pose="point",
  items=[
   dict(scene="c_air", label="✈️ Airport", say="I'm here on vacation for a week.", keys=["on vacation"], mean="answer: purpose of your visit?"),
   dict(scene="c_taxi", label="🚕 Taxi", say="Keep the change.", keys=["Keep the change"], ipa="/kiːp ðə tʃeɪndʒ/", mean="the driver keeps the extra money"),
   dict(scene="c_hotel", label="🛎️ Hotel", say="I have a reservation under Leo.", keys=["reservation"], ipa="/ˌrezɚˈveɪʃən/", mean="a booking made before", ex="Is a late checkout possible?"),
   dict(scene="c_food", label="🍔 Restaurant", say="Could I get the check, please?", keys=["the check"], ipa="/ðə tʃek/", mean="the bill in American English"),
   dict(scene="c_lost", label="🧭 Lost", say="Where's the nearest subway station?", keys=["nearest"], ipa="/ˈnɪrɪst/", mean="the closest", ex="Go straight, you can't miss it."),
   dict(scene="c_help", label="💊 Pharmacy", say="I have a sore throat.", keys=["sore throat"], ipa="/sɔːr θroʊt/", mean="pain in your throat"),
  ], end_a="HOW MANY", end_b="DID YOU KNOW?", cta=["💬 Comment your score /6", "🎮 Play City Survival on YouTube", "🔗 Practice: link in bio"]),
}

CAROUSELS.update({
"c24_sorry": dict(a="STOP SAYING", b="SORRY", sub="5 better ways to apologize 🙏", bg="pink", pose="oops",
  items=[
   dict(scene="k48_bump", label="Small, casual mistake", bad="Sorry sorry sorry!", say="My bad!", keys=["My bad"], ipa="/maɪ bæd/", mean="casual: that was my fault", ex="Oops, wrong cup. My bad!"),
   dict(scene="k48_wait", label="Someone waited for you", say="Sorry to keep you waiting.", keys=["keep you waiting"], ipa="/kiːp juː ˈweɪtɪŋ/", mean="polite, when you are late to start", ex="Sorry to keep you waiting. Shall we begin?"),
   dict(scene="k48_mail", label="Formal email", say="I apologize for the delay.", keys=["apologize"], ipa="/əˈpɑːlədʒaɪz/", mean="formal: sorry this is late", ex="I apologize for the delay in my reply."),
   dict(scene="k48_own", label="Take responsibility", say="That's on me.", keys=["on me"], ipa="/ðæts ɑːn miː/", mean="it was my fault and I accept it", ex="I forgot the file. That's on me."),
   dict(scene="k48_pass", label="Passing through a crowd", bad="Sorry! Sorry!", say="Excuse me, coming through.", keys=["coming through"], ipa="/ˈkʌmɪŋ θruː/", mean="please let me pass"),
  ], end_a="WHICH ONE", end_b="DO YOU USE?", cta=["💬 Comment your favorite", "💾 Save this for later", "🔗 Practice: link in bio"]),
"c26_texting": dict(a="TEXTING", b="ENGLISH", sub="5 short forms everyone uses 📱", bg="blue", pose="speak",
  items=[
   dict(scene="k48_brb", label="BRB", say="Be right back.", keys=["right back"], ipa="/bi raɪt bæk/", mean="I will return in a minute", ex="BRB, the pizza guy is here!"),
   dict(scene="k48_idk", label="IDK", say="I don't know.", keys=["don't know"], ipa="/aɪ doʊnt noʊ/", mean="I have no idea", ex="IDK, ask Leo 🤷"),
   dict(scene="k48_asap", label="ASAP", say="As soon as possible.", keys=["soon as possible"], ipa="/ˈeɪsæp/", mean="very quickly", ex="Please send it ASAP."),
   dict(scene="k48_fyi", label="FYI", say="For your information.", keys=["information"], ipa="/ˌef waɪ ˈaɪ/", mean="just so you know", ex="FYI, class starts at 3 today."),
   dict(scene="k48_imo", label="IMO", say="In my opinion.", keys=["opinion"], ipa="/əˈpɪnjən/", mean="what I think", ex="IMO, the blue one looks better."),
  ], end_a="TEXT ME", end_b="IN ENGLISH!", cta=["💬 Reply with your favorite", "💾 Save this list", "🔗 Practice: link in bio"]),
"c28_makedo": dict(a="MAKE", b="OR DO?", sub="5 combos learners mix up 🤔", bg="green", pose="think",
  items=[
   dict(scene="k48_dec", label="A choice", bad="do a decision", say="make a decision", keys=["make"], ipa="/meɪk ə dɪˈsɪʒən/", mean="choose something", ex="I need to make a decision today."),
   dict(scene="k48_dish", label="After dinner", bad="make the dishes", say="do the dishes", keys=["do"], ipa="/duː ðə ˈdɪʃɪz/", mean="wash the plates and cups", ex="You cook, I'll do the dishes."),
   dict(scene="k48_oops", label="Oops", bad="do a mistake", say="make a mistake", keys=["make"], ipa="/meɪk ə mɪˈsteɪk/", mean="get something wrong", ex="Everyone makes mistakes. Keep going!"),
   dict(scene="k48_best", label="Try hard", bad="make your best", say="do your best", keys=["do"], ipa="/duː jʊr best/", mean="try as hard as you can", ex="Just do your best on the test."),
   dict(scene="k48_plan", label="The future", bad="do a plan", say="make a plan", keys=["make"], ipa="/meɪk ə plæn/", mean="decide what to do later", ex="Let's make a plan for Sunday."),
  ], end_a="MAKE OR DO:", end_b="___ HOMEWORK?", cta=["💬 Comment your answer", "💾 Save this list", "🔗 Practice: link in bio"]),
})

# ---- Week 30 Nov to 06 Dec 2026 ----
CAROUSELS.update({
"c01_idioms": dict(a="FOOD", b="IDIOMS", sub="5 tasty phrases natives use 🍰", bg="orange", pose="yay",
  items=[
   dict(scene="k49_cake", label="Very easy", say="It's a piece of cake.", keys=["piece of cake"], ipa="/piːs əv keɪk/", mean="very, very easy", ex="The test? A piece of cake!"),
   dict(scene="k49_beans", label="Tell a secret", say="Who spilled the beans?", keys=["spilled the beans"], ipa="/spɪld ðə biːnz/", mean="told a secret too early", ex="The party was a surprise, but Leo spilled the beans."),
   dict(scene="k49_nut", label="Short version", say="In a nutshell, it worked.", keys=["In a nutshell"], ipa="/ɪn ə ˈnʌtʃel/", mean="in very few words", ex="In a nutshell: we won!"),
   dict(scene="k49_bacon", label="Earn money", say="She brings home the bacon.", keys=["brings home the bacon"], ipa="/brɪŋz hoʊm ðə ˈbeɪkən/", mean="earns the money for the family"),
   dict(scene="k49_cucumber", label="Very calm", say="He's cool as a cucumber.", keys=["cool as a cucumber"], ipa="/kuːl æz ə ˈkjuːkʌmbɚ/", mean="very calm, even under stress", ex="Exam day and she's cool as a cucumber."),
  ], end_a="WHICH ONE", end_b="IS NEW TO YOU?", cta=["💬 Comment your favorite", "💾 Save these idioms", "🔗 Practice: link in bio"]),
"c03_email": dict(a="EMAIL", b="ENGLISH", sub="5 phrases for polite emails ✉️", bg="blue", pose="speak",
  items=[
   dict(scene="k49_hope", label="Friendly start", bad="Dear Sir, how are you?", say="I hope you're doing well.", keys=["doing well"], ipa="/ˈduːɪŋ wel/", mean="a warm, simple opener"),
   dict(scene="k49_reach", label="Say why you write", say="I'm reaching out about the meeting.", keys=["reaching out"], ipa="/ˈriːtʃɪŋ aʊt/", mean="I'm contacting you about"),
   dict(scene="k49_attach", label="Files", bad="I send you the file in attach.", say="Please find attached the report.", keys=["find attached"], ipa="/faɪnd əˈtætʃt/", mean="the file is added to this email"),
   dict(scene="k49_clarify", label="Ask politely", say="Could you clarify the deadline?", keys=["clarify"], ipa="/ˈklerəfaɪ/", mean="explain more clearly", ex="Could you clarify what you mean by soon?"),
   dict(scene="k49_regards", label="Close the email", bad="Bye bye!", say="Best regards, Fury", keys=["Best regards"], ipa="/best rɪˈɡɑːrdz/", mean="a polite way to end an email"),
  ], end_a="SAVE IT FOR", end_b="YOUR NEXT EMAIL", cta=["💬 Which one do you use most?", "💾 Save for work", "🔗 Practice: link in bio"]),
"c05_inonat": dict(a="IN, ON", b="OR AT?", sub="Time prepositions made easy ⏰", bg="green", pose="think",
  items=[
   dict(scene="k49_in1", label="IN: months, years, seasons", bad="on December", say="in December", keys=["in"], ipa="/ɪn dɪˈsembɚ/", mean="long periods of time", ex="It snows in winter."),
   dict(scene="k49_on", label="ON: days and dates", bad="in Monday", say="on Monday", keys=["on"], ipa="/ɑːn ˈmʌndeɪ/", mean="days and special dates", ex="See you on my birthday!"),
   dict(scene="k49_at", label="AT: clock times", bad="in 7 o'clock", say="at 7 o'clock", keys=["at"], ipa="/æt ˈsevən əˈklɑːk/", mean="exact times", ex="Class starts at 9."),
   dict(scene="k49_in2", label="IN: parts of the day", bad="at the morning", say="in the morning", keys=["in"], ipa="/ɪn ðə ˈmɔːrnɪŋ/", mean="morning, afternoon, evening", ex="I study in the evening."),
   dict(scene="k49_night", label="The exception", bad="in the night", say="at night", keys=["at"], ipa="/æt naɪt/", mean="night is different!", ex="I can't sleep at night."),
  ], end_a="QUIZ:", end_b="___ THE WEEKEND?", cta=["💬 Comment: in, on or at?", "💾 Save this rule", "🔗 Practice: link in bio"]),
})

