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
