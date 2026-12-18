# FuryVocab Podcast Episode 53: Online Shopping and Returns in English (browse, order, delivery, problems, return and refund)
from pk import part
SCENES = {
 "p53_hello": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("🎧", 460, 80, 130), ("🛒", 690, 90, 110), ("📱", 640, 240, 90)], "wave", "ONLINE SHOPPING"),
 "p53_browse": (("#E2F3FF", "#F5FBFF", "#CFD8E3"), [("🔎", 460, 80, 130), ("⭐", 690, 100, 110), ("👟", 640, 240, 90)], "think", "BROWSING"),
 "p53_order": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("🛒", 460, 80, 130), ("💳", 690, 100, 110), ("🎟️", 640, 240, 90)], "speak", "CHECKOUT"),
 "p53_deliver": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("📦", 460, 80, 130), ("🚚", 690, 100, 110), ("🚪", 640, 240, 90)], "point", "DELIVERY"),
 "p53_return": (("#FFEBDD", "#FFF7F1", "#E2C2A2"), [("↩️", 460, 80, 130), ("🧾", 690, 100, 110), ("💵", 640, 240, 90)], "oops", "RETURNS"),
}
PARTS = [
 part("intro", "Welcome to the FuryVocab Podcast 🎙️", "p53_hello", """
F Hi everyone, welcome to the FuryVocab podcast. I'm Fury.
L And I'm Leo. My cart has forty items and no money.
F That's not a cart. That's a wish list.
L Exactly.
F Today is online shopping English.
L Reading product pages, checking out, tracking a package, and returning things.
F These words appear on every shopping app.
L And in many customer service chats.
F When you hear your turn, pause and speak.
L Let's click start.
"""),
 part("browse", "Part 1 · Browsing and Reading Reviews 🔎", "p53_browse", """
F First, you search for something.
L I'm looking for a pair of running shoes.
F You can filter by size, color and price.
L Filter means show only the results you want.
F Check the description and the reviews.
L A review is what other buyers wrote.
F The rating is five stars out of five.
L It says, true to size.
F True to size means the size is what you expect.
L Or, it runs small. Runs small means it fits smaller than normal.
F Look for in stock or out of stock.
L Out of stock means none left right now.
F Your turn. Say what you're looking for. I'm looking for. |p
L Specific. The search bar is happy.
"""),
 part("order", "Part 2 · Add to Cart and Check Out 💳", "p53_order", """
F Now you buy.
L Click add to cart.
F The cart is your digital basket.
L Then go to checkout.
F Checkout is the final page where you pay.
L Enter your shipping address and choose a payment method.
F Shipping means sending the item to you.
L Is there free shipping? Free shipping means no delivery fee.
F Use a discount code or a coupon.
L Then check the total. Does it include tax?
F Tax is extra money charged by the government.
L Then click place order.
F You'll get an order confirmation by email.
L Your turn. Ask if shipping is free. Is there. |p
F Good. Your money feels safer already.
"""),
 part("deliver", "Part 3 · Delivery and Tracking 📦", "p53_deliver", """
F After the order, you wait.
L Where is my package? Let me check the tracking number.
F A tracking number lets you follow the parcel.
L Your order has been shipped.
F Shipped means sent from the shop.
L The estimated delivery date is Thursday.
F Estimated means a careful guess.
L The courier will leave it at the door.
F A courier is a person who delivers parcels.
L Sometimes you need to sign for it.
F If you're not home, the courier leaves a card.
L And you can pick it up at the post office.
F Your turn. Ask when your order will arrive. When will my order. |p
L Clear. The courier is coming.
"""),
 part("return", "Part 4 · Problems and Returns ↩️", "p53_return", """
F Sometimes the order is not right.
L It's the wrong size.
F It arrived damaged.
L Damaged means broken or hurt.
F It doesn't look like the photo.
L I'd like to return this item, please.
F Return means send it back.
L What's your return policy?
F A policy is the rule of the shop.
L You may have thirty days to return it.
F Keep the receipt and the original box.
L A receipt shows what you paid.
F Then you get a refund or an exchange.
L Exchange means take a different size or color.
F Your turn. Ask to return something. I'd like to return. |p
L Polite and direct. Excellent.
"""),
 part("chat", "Part 5 · Writing to Customer Support 💬", "p53_return", """
F You can also write a message.
L Hello, I ordered a blue jacket on Monday. The order number is five two eight.
F The order number helps them find it.
L Unfortunately, the zip is broken.
F Unfortunately means sadly.
L Could you send a replacement, or give me a refund?
F Add, I attached a photo.
L Attached means joined to the message.
F End with, thank you for your help. I look forward to your reply.
L Look forward to means wait happily for.
F Your turn. Say the problem with your item. Unfortunately, the. |p
L Beautiful. That is a five star message.
"""),
 part("fix", "Quick Fixes 🔧", "p53_hello", """
F Let's fix some shopping mistakes.
L Number one. I want money back.
F Say, I'd like a refund, please.
L Number two. The package is lost.
F Say, my package hasn't arrived yet.
L Number three. It's too small.
F Say, it doesn't fit. Do you have a larger size?
L Your turn. Ask for a larger size. Do you have. |p
F Smooth.
"""),
 part("practice", "Practice · A Return Chat 🎧", "p53_hello", """
F Now a full chat. I'm support. Leo is the customer.
F Hello, this is Fury from support. How can I help?
L Hi, I bought running shoes, but they're too small.
F I'm sorry about that. May I have your order number?
L It's seven one three.
F Thank you. Would you like an exchange or a refund?
L An exchange, please. A larger size.
F Done. You'll get a return label by email.
F Your turn. You're the customer. Explain the problem. |p
L Ask for an exchange. |p
F Thank the support agent. |p
L Great. The shoes will fit now.
"""),
 part("recap", "Review and Quiz 📝", "p53_hello", """
F Quiz time. Answer before Leo does.
F What's the final page where you pay? |p
L Checkout.
F What means no delivery fee? |p
L Free shipping.
F What's the rule of the shop for returns? |p
L Return policy.
F What does it runs small mean? |p
L It fits smaller than normal.
F What shows what you paid? |p
L A receipt.
F Great. Your challenge is to read one product review in English today.
L More shopping and daily English are at english dot fast furious markets dot com.
F Thanks for listening, and see you next time.
L Bye! I'm returning my wish list.
"""),
]
VOCAB = [
 ("filter", "p53_browse", "/ˈfɪltər/", "show only some results"),
 ("runs small", "p53_browse", "/rʌnz smɔːl/", "fits smaller"),
 ("checkout", "p53_order", "/ˈtʃekaʊt/", "page where you pay"),
 ("shipping", "p53_order", "/ˈʃɪpɪŋ/", "sending to you"),
 ("tracking number", "p53_deliver", "/ˈtrækɪŋ ˈnʌmbər/", "code to follow it"),
 ("courier", "p53_deliver", "/ˈkʊriər/", "delivery person"),
 ("policy", "p53_return", "/ˈpɑːləsi/", "the shop's rule"),
 ("receipt", "p53_return", "/rɪˈsiːt/", "proof of payment"),
 ("exchange", "p53_return", "/ɪksˈtʃeɪndʒ/", "take another one"),
]
