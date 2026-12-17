# FuryVocab Podcast Episode 45: Getting Around by Bus and Train in English
from pk import part
SCENES = {
 "p45_hello": (("#E2F3FF", "#F5FBFF", "#CFD8E3"), [("🚌", 460, 80, 130), ("🚆", 690, 90, 110), ("🎫", 640, 240, 90)], "wave", "ON THE MOVE"),
 "p45_ticket": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("🎫", 460, 80, 130), ("💳", 690, 100, 110), ("🏧", 640, 240, 90)], "point", "TICKETS"),
 "p45_platform": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("🚉", 460, 80, 130), ("🕗", 690, 100, 110), ("📢", 640, 240, 90)], "think", "PLATFORM"),
 "p45_ride": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("🚍", 460, 80, 130), ("💺", 690, 100, 110), ("🔔", 640, 240, 90)], "speak", "ON BOARD"),
 "p45_problem": (("#FFEBDD", "#FFF7F1", "#E2C2A2"), [("⚠️", 460, 80, 130), ("🚧", 690, 100, 110), ("😟", 640, 240, 90)], "oops", "DELAYS"),
}
PARTS = [
 part("intro", "Welcome to the FuryVocab Podcast 🎙️", "p45_hello", """
F Hi everyone, welcome to the FuryVocab podcast. I'm Fury.
L And I'm Leo. I once rode a bus to the end of the line by accident.
F Was it nice?
L Lovely field. No way home.
F Today we learn to get around by bus and train in English.
L You'll buy a ticket, find the platform, ride, and fix problems.
F These phrases work at home and on a trip.
L When you hear your turn, pause and answer out loud.
F Cards ready. Let's go.
"""),
 part("ticket", "Part 1 · Buying a Ticket 🎫", "p45_ticket", """
F At the ticket window, say where you're going first.
L One ticket to Central Station, please.
F The clerk may ask, single or return?
L Single means one way. Return means there and back.
F In American English you'll also hear, one way or round trip?
L To save money, ask, is there a day pass?
F A day pass lets you ride as much as you like for one day.
L How much is the fare?
F Fare is the price of the ride.
L Can I pay by card, or is it cash only?
F At a machine, you might see, tap your card here.
L Tap means touch it quickly on the reader.
F And if the machine eats your money, say, the machine took my money but didn't give me a ticket.
L That sentence has saved me twice.
F Your turn. Buy a return ticket to the airport. A return ticket. |p
L Perfect. You're going there, and you're coming back.
"""),
 part("platform", "Part 2 · Finding the Platform 🚉", "p45_platform", """
F Now find your train. A platform is where you wait next to the track.
L Ask, which platform is the train to the airport?
F Or, is this the right platform for the city center?
L You may hear, you want platform three, over the bridge.
F When's the next train?
L Every ten minutes, or, the next one is at quarter past.
F Quarter past means fifteen minutes after the hour.
L Do I have to change trains?
F Change means get off one train and get on another.
L Yes, change at Park Street for the blue line.
F A line is one route, often with its own color.
L Announcements can be fast. Listen for the place name and the number.
F Your turn. Ask which platform goes to the city center. Which platform. |p
L Great question. Now walk to it with confidence.
"""),
 part("ride", "Part 3 · On Board 🚍", "p45_ride", """
F On the bus or train, politeness helps a lot.
L Excuse me, is this seat taken?
F It means, is someone sitting here?
L The answer might be, no, go ahead.
F If you see someone who needs the seat, say, would you like to sit down?
L To get past people, say, excuse me, this is my stop.
F A stop is where the bus lets people on and off.
L Does this train stop at the museum?
F How many stops is it from here?
L Could you let me know when we get there?
F Get there means arrive.
L And when you get off the bus, many people say thank you to the driver.
F Your turn. Ask if a seat is free. Is this. |p
L Very polite. The seat is yours.
"""),
 part("problem", "Part 4 · Delays and Mistakes ⚠️", "p45_problem", """
F Things go wrong. Trains are late. Buses get full.
L The board says delayed. That means later than planned.
F Cancelled means it's not coming at all.
L Ask, do you know how long the delay is?
F Or, is there another way to get to the airport?
L A replacement bus is a bus that runs instead of the train.
F If you took the wrong one, say, I think I got on the wrong train.
L Which one should I take to go back?
F If you missed it, I've just missed my train. Can I use this ticket on the next one?
L Missed means you were too late to get on.
F Stay calm and repeat the place you need.
L I repeated field, field, field. It did not help.
F Your turn. Say you got on the wrong bus. I think. |p
L Honest and clear. Help is on the way.
"""),
 part("fix", "Quick Fixes 🔧", "p45_ride", """
F Let's fix common travel mistakes.
L Number one. I will go by the foot.
F Say, I'll go on foot.
L By bus, by train, by taxi, but on foot.
F Number two. I'm in the bus.
L Say, I'm on the bus.
F On the bus, on the train, on the plane. In a car, in a taxi.
L Number three. How long time does it take?
F Say, how long does it take?
L Your turn. Say you walk to work. I go to work. |p
F On foot. Healthy and correct.
"""),
 part("practice", "Practice · One Full Journey 🎫", "p45_ticket", """
F Let's act out a whole journey. I'm the clerk. Leo is the traveler.
L Hi, one ticket to the airport, please.
F Single or return?
L Return, please. How much is the fare?
F Twelve dollars. You can tap your card.
L Which platform is it?
F Platform two. You change at Park Street.
L When's the next train?
F In four minutes. Have a good trip.
L Thank you. Excuse me, is this seat taken?
F Your turn. You're the traveler. Ask for your ticket. |p
L Ask which platform. |p
F Ask how long it takes. |p
L You made it. No fields today.
"""),
 part("recap", "Review and Quiz 📝", "p45_hello", """
F Quiz time. Answer before Leo does.
F What's the price of a ride called? |p
L The fare.
F What's a ticket there and back? |p
L A return, or a round trip.
F What does delayed mean? |p
L Later than planned.
F How do you ask if a seat is free? |p
L Is this seat taken?
F What means get off one train and get on another? |p
L Change.
F Great job. Your challenge is to describe your way to work in three sentences.
L More speaking practice is waiting at english dot fast furious markets dot com.
F Thanks for listening, and see you next time.
L Bye! This time I'm checking the sign first.
"""),
]
VOCAB = [
 ("fare", "p45_ticket", "/fer/", "the price of a ride"),
 ("return", "p45_ticket", "/rɪˈtɝːn/", "there and back"),
 ("day pass", "p45_ticket", "/ˈdeɪ pæs/", "ride all day"),
 ("platform", "p45_platform", "/ˈplætfɔːrm/", "where you wait for a train"),
 ("change", "p45_platform", "/tʃeɪndʒ/", "switch trains"),
 ("stop", "p45_ride", "/stɑːp/", "where the bus lets people off"),
 ("delayed", "p45_problem", "/dɪˈleɪd/", "later than planned"),
 ("cancelled", "p45_problem", "/ˈkænsəld/", "not coming"),
 ("on foot", "p45_ride", "/ɑːn fʊt/", "walking"),
]
