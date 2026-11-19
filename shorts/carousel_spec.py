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
