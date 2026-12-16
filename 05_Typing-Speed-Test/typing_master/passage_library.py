"""Original practice passages used by the typing application."""

from dataclasses import dataclass


@dataclass(frozen=True)
class PracticePassage:
    """A titled passage for typing practice."""

    title: str
    text: str
    category: str = "General"


PASSAGE_CATEGORIES = ("General", "Technology", "Business", "Education")


PASSAGES = (
    PracticePassage(
        "Steady Practice",
        "Careful practice turns small improvements into reliable skills. "
        "Read each line at a steady pace, keep your hands relaxed, and focus "
        "on accuracy before speed. When a mistake happens, correct it calmly "
        "and continue. A clear workspace and a patient mindset can make every "
        "session more productive. Consistent effort, even for a few minutes "
        "each day, helps build confidence and stronger habits over time.",
    ),
    PracticePassage(
        "The Neighborhood Library",
        "On Tuesday afternoons, the neighborhood library stays open late. "
        "Students gather near the windows, while a volunteer helps visitors "
        "find books in unfamiliar languages. The building is quiet, yet "
        "never still: pages turn, ideas travel, and neighbors learn from "
        "one another.",
        "Education",
    ),
    PracticePassage(
        "A Sensor Above the Fields",
        "Before sunrise, a small weather station records temperature, wind, "
        "and rainfall. Its readings help a farmer decide when to irrigate, "
        "but the numbers are only part of the picture. Soil, plant health, "
        "and a forecast can all change the best choice for the day.",
        "Technology",
    ),
    PracticePassage(
        "Preparing a Clear Proposal",
        "A useful proposal begins with a specific problem, not a long list "
        "of impressive claims. The writer describes the intended result, "
        "estimates the resources required, and names the people responsible. "
        "When readers can follow the reasoning, they are better prepared "
        "to discuss costs, timing, and possible trade-offs.",
        "Business",
    ),
    PracticePassage(
        "A Walk Along the Estuary",
        "At the meeting place of river and sea, the water changes direction "
        "with the tide. Mudflats provide food for migrating birds, and reeds "
        "slow the waves before they reach the shore. An estuary may look "
        "restless, but its shifting edges shelter a remarkable variety of life.",
    ),
    PracticePassage(
        "The Morning Train",
        "Mara takes the same train each weekday, though the journey rarely "
        "feels identical. One morning she reads beside a sleeping child; "
        "another day, she gives up her seat to an older passenger. By the "
        "time the doors open downtown, the carriage has become a small "
        "cross-section of the city.",
    ),
    PracticePassage(
        "Small Experiments at Home",
        "A kitchen table can become a simple science bench. Place one seed "
        "in a sunny window and another in a cupboard, then give both the "
        "same amount of water. Record what happens each day. The comparison "
        "will not answer every question, but careful notes make a modest "
        "experiment more useful.",
    ),
    PracticePassage(
        "Notes That Travel Well",
        "Good meeting notes do more than preserve every sentence. They "
        "identify decisions, list open questions, and name the person who "
        "will follow up. A colleague who missed the discussion should still "
        "be able to understand what happens next. Clear notes save time "
        "without pretending that every detail matters equally.",
        "Business",
    ),
    PracticePassage(
        "A Better Meeting",
        "The team replaced its weekly hour-long meeting with a focused "
        "twenty-minute check-in. Everyone shares progress beforehand, so "
        "the live conversation can concentrate on obstacles and choices. "
        "Some topics still need a longer discussion, but fewer people now "
        "leave wondering why they were invited.",
        "Business",
    ),
    PracticePassage(
        "Repair Before Replacing",
        "When the desk lamp stopped working, I checked the plug before "
        "shopping for another one. The loose switch was easy to repair, "
        "and the old metal shade still looked good. Fixing an object can "
        "save money, prevent waste, and teach us to notice how everyday "
        "things are made.",
    ),
    PracticePassage(
        "Learning a New Instrument",
        "A beginner does not need to play quickly to make progress. Short "
        "practice sessions build steady fingers, especially when each one "
        "has a clear purpose. Today might be devoted to rhythm; tomorrow, "
        "to a difficult chord. Gradually, separate movements join into "
        "music that once seemed impossible.",
        "Education",
    ),
    PracticePassage(
        "The Market Stall",
        "At the Saturday market, a handwritten sign explains where the "
        "pears were grown. Customers ask how to store them, and the seller "
        "offers a sample before describing the different varieties. A "
        "friendly exchange can be as important as the sale: trust often "
        "begins with a useful answer.",
        "Business",
    ),
    PracticePassage(
        "Code Review",
        "A thoughtful code review checks whether a change is understandable "
        "as well as whether it works. Reviewers ask about edge cases, point "
        "out confusing names, and acknowledge choices that simplify the "
        "design. Specific questions are more helpful than vague criticism, "
        "because they give the author something concrete to consider.",
        "Technology",
    ),
    PracticePassage(
        "The Night Sky",
        "Far from the brightest streetlights, more stars become visible. "
        "A pair of binoculars can reveal the Moon's uneven surface, although "
        "the unaided eye is enough to notice its changing shape. Keeping a "
        "simple sky journal helps observers recognize patterns that are "
        "easy to miss on a single evening.",
    ),
    PracticePassage(
        "Keeping Promises",
        "A promise is easier to keep when it is realistic and clear. If a "
        "deadline begins to look doubtful, an early conversation gives "
        "everyone time to adjust. People do not expect perfect plans; they "
        "value honest updates and dependable follow-through. Reliability is "
        "built through many small choices, not a single grand gesture.",
        "Business",
    ),
    PracticePassage(
        "Planning a Shared Garden",
        "The residents measured the sunny patch beside their building before "
        "choosing what to plant. They set aside room for paths, a rain barrel, "
        "and a bench where visitors could rest. Because each household had "
        "different experience, the group paired new gardeners with people "
        "who already knew the local soil.",
    ),
    PracticePassage(
        "A Calm Inbox",
        "An inbox becomes easier to manage when every message has a next "
        "step. Some can be answered at once; others belong on a calendar "
        "or in a task list. Newsletters that no longer help can be removed. "
        "The goal is not an empty screen, but a reliable way to find "
        "important work.",
        "Business",
    ),
    PracticePassage(
        "The Museum Guide",
        "Rather than reciting dates, the museum guide asks visitors to "
        "notice the tiny marks on a clay bowl. A child spots a fingerprint "
        "near its rim, and the group imagines the hands that shaped it. "
        "Objects become easier to remember when people have time to look "
        "closely and form their own questions.",
        "Education",
    ),
    PracticePassage(
        "Testing the Bridge Model",
        "In the classroom, a bridge made from paper strips held more weight "
        "after the students folded the supports into triangles. They tested "
        "one change at a time and wrote down each result. The model was "
        "small, yet the method reflected real engineering: observe, measure, "
        "revise, and test again.",
        "Education",
    ),
    PracticePassage(
        "A Shop's First Month",
        "During its first month, the repair shop tracked which services "
        "customers requested most often. The owner compared that list with "
        "the hours available and adjusted the schedule. A few numbers could "
        "not explain every decision, but they showed where demand was "
        "growing and when an extra appointment might be worthwhile.",
        "Business",
    ),
    PracticePassage(
        "A Family Recipe",
        "The recipe card says to add flour until the dough feels soft, an "
        "instruction that makes sense only after watching someone bake. "
        "Weighing the ingredients helped us repeat the loaf, while a note "
        "about the warm kitchen explained why it rose so quickly. Family "
        "knowledge often lives between the written lines.",
    ),
    PracticePassage(
        "Digital Maps and Detours",
        "A navigation app can find a quick route, but local knowledge still "
        "matters. When roadworks closed the usual bridge, the screen "
        "suggested a narrow lane that was unsuitable for a delivery van. "
        "The driver checked a printed notice and chose a wider road instead. "
        "Useful tools support judgment; they do not replace it.",
        "Technology",
    ),
    PracticePassage(
        "Questions in the Classroom",
        "When a student asks an unexpected question, a teacher can turn it "
        "into a shared investigation. The class writes down what it already "
        "knows, then identifies which evidence would help. Not every answer "
        "appears during the lesson. Still, learning to ask a precise "
        "question is valuable on its own.",
        "Education",
    ),
    PracticePassage(
        "The Orchard in Spring",
        "After winter, the orchard floor brightens with small flowers. "
        "Bees visit the blossoms while the grower watches for a late frost. "
        "A gentle breeze carries pollen from tree to tree, but heavy rain "
        "can interrupt the work. The harvest is months away; for now, "
        "careful observation is part of tending the crop.",
    ),
    PracticePassage(
        "Listening Across Distance",
        "On a video call, the clearest conversation begins before anyone "
        "speaks: the microphone is tested, the room is quiet, and names "
        "appear beside each face. When a delay makes people talk over one "
        "another, a short pause helps. Good remote communication depends "
        "on patience as much as on equipment.",
        "Technology",
    ),
    PracticePassage(
        "Packing for a Field Trip",
        "The class checked the forecast before filling its backpacks. "
        "Water, a notebook, and a light rain jacket went in first; bulky "
        "items stayed behind. Each student carried a different map section, "
        "so the group had to share information along the trail. Preparation "
        "made the outing safer without making it complicated.",
        "Education",
    ),
    PracticePassage(
        "The Local Repair Café",
        "Once a month, volunteers bring tools to the community hall and "
        "help visitors examine broken household items. A loose chair joint "
        "may need glue, while a radio might require a new cable. Some "
        "objects cannot be saved, yet the shared effort still teaches "
        "practical skills and keeps useful materials in circulation.",
    ),
    PracticePassage(
        "A Reliable Backup",
        "A backup is useful only if it can be restored. The design team "
        "stores copies in a separate location and checks them on a regular "
        "schedule. After one test exposed a missing folder, they corrected "
        "the process before an emergency occurred. A quiet rehearsal can "
        "prevent a very stressful day.",
        "Technology",
    ),
    PracticePassage(
        "Water in the City",
        "Rain that lands on a paved street has few places to go. Gardens, "
        "tree pits, and small wetlands can slow runoff before it reaches "
        "drains. These green spaces also cool nearby sidewalks during hot "
        "weather. City planners study slopes and soil so that new plantings "
        "help both people and waterways.",
    ),
    PracticePassage(
        "The Customer's Journey",
        "A customer may discover a service online, ask a question by phone, "
        "and complete a purchase in person. If each step tells a different "
        "story, confidence fades. The business mapped the whole journey "
        "and found that one unclear form caused most delays. Improving that "
        "small handoff made the experience feel much simpler.",
        "Business",
    ),
    PracticePassage(
        "A Window Herb Garden",
        "Basil and mint thrive on the kitchen sill when their pots drain "
        "well and receive enough light. I rotate each container every few "
        "days so the stems do not lean toward the glass. Fresh leaves are "
        "easy to snip, but regular watering matters more than a fancy "
        "collection of gardening tools.",
    ),
    PracticePassage(
        "The Value of a Draft",
        "A first draft is a place to discover what the writer thinks. "
        "Sentences may wander, evidence might be missing, and the ending "
        "can wait. During revision, the author checks the central idea, "
        "moves paragraphs into a useful order, and removes words that "
        "distract. Improvement is easier when drafting and editing are "
        "treated as different tasks.",
        "Education",
    ),
    PracticePassage(
        "A Short Interview",
        "Before interviewing a craft worker, Lena prepared a few open "
        "questions and read about the workshop. She listened without "
        "rushing to fill every pause. A follow-up question about a worn "
        "tool led to a story no article had mentioned. Preparation created "
        "a starting point; attention made the conversation worthwhile.",
    ),
    PracticePassage(
        "Robots on the Workshop Floor",
        "At the packaging plant, a compact robot moves boxes from a belt "
        "to a pallet. Sensors stop the arm whenever a person enters its "
        "working zone. Operators still inspect the boxes and handle unusual "
        "orders. Automation changes the sequence of tasks; it does not "
        "remove the need for skilled people to oversee the process.",
        "Technology",
    ),
    PracticePassage(
        "Learning from Old Records",
        "A town's paper archives reveal how its streets changed over time. "
        "A map from one decade shows a rail line where a park now stands, "
        "while meeting notes explain why the route moved. Historians compare "
        "several records instead of trusting a single account. Careful "
        "reading turns scattered documents into a more balanced story.",
        "Education",
    ),
    PracticePassage(
        "Choosing a Fair Price",
        "Setting a fair price requires more than adding a profit margin. "
        "A maker considers material costs, working time, and what customers "
        "understand about the product. If an estimate changes, explaining "
        "the reason is better than surprising the buyer at checkout. "
        "Transparency helps a small business build relationships that last.",
        "Business",
    ),
    PracticePassage(
        "Birds at the Station",
        "Swallows nest beneath the old station roof each spring. Commuters "
        "often pause to watch the adults carry food into the dark corners. "
        "A small sign asks people to keep the walkway clear during nesting "
        "season. Sharing a busy space with wildlife takes little effort "
        "when everyone understands why it matters.",
    ),
    PracticePassage(
        "An Open Data Notice",
        "The science office released a table of river measurements for "
        "public use. Each column includes a plain-language description, "
        "a unit, and the date of collection. Staff also noted which readings "
        "were estimated. These details help other researchers reuse the "
        "figures without confusing an observation with a conclusion.",
        "Technology",
    ),
    PracticePassage(
        "A Bicycle Tune-Up",
        "Before the weekend ride, Jamal squeezed both brake levers and "
        "checked that the tires felt firm. He wiped dust from the chain, "
        "then spun each wheel to listen for a scrape. The quick inspection "
        "revealed a loose reflector, not a serious fault. A few minutes "
        "of attention made the bicycle ready for the road.",
    ),
    PracticePassage(
        "Measuring Light",
        "A photographer placed a light meter beside the window and recorded "
        "how the reading changed as clouds crossed the sky. The room seemed "
        "bright to the eye, yet the camera needed a longer exposure. "
        "Measurements do not replace artistic choices; they help explain "
        "why an image looks different from the scene remembered.",
    ),
    PracticePassage(
        "Welcoming a New Colleague",
        "On a new employee's first day, a printed schedule can answer "
        "questions that might otherwise feel awkward to ask. A teammate "
        "shows where shared files live and explains which meetings are "
        "optional. The welcome is most effective when it continues beyond "
        "one morning, giving the newcomer room to settle into the work.",
        "Business",
    ),
    PracticePassage(
        "The Shared Calendar",
        "A shared calendar helps the clinic coordinate rooms, equipment, "
        "and staff breaks. Color labels distinguish appointments from "
        "maintenance, while a short note describes unusual arrangements. "
        "The team reviews the schedule each morning because plans can "
        "change overnight. A visible source of truth prevents avoidable "
        "confusion.",
        "Business",
    ),
    PracticePassage(
        "A Walk Without Headphones",
        "During a quiet walk, I noticed the uneven rhythm of a woodpecker "
        "and the soft scrape of leaves across the path. Without a podcast "
        "playing, ordinary sounds seemed newly distinct. The walk did not "
        "solve any difficult problem, but it gave my attention a chance "
        "to rest before the next task.",
    ),
    PracticePassage(
        "A Simple Science Fair",
        "For the science fair, Noor compared how quickly three fabrics "
        "dried after being dampened with equal amounts of water. She kept "
        "the samples in the same room and recorded their weight at set "
        "intervals. Her chart made the result easy to see, and a note about "
        "room temperature helped explain the limits of the test.",
        "Education",
    ),
    PracticePassage(
        "Letters from the Coast",
        "The lighthouse keeper's letters describe fog that swallowed the "
        "harbor and clear nights when every ship's lamp could be seen. "
        "They mention repairs, visitors, and the arrival of winter supplies. "
        "Read together, these ordinary details offer a vivid record of "
        "coastal life without turning the writer into a hero.",
    ),
    PracticePassage(
        "The Community Workshop",
        "A vacant storefront became a shared workshop after neighbors "
        "organized a tool library. Members reserve a drill or sewing machine "
        "online, then return it clean for the next person. Safety lessons "
        "are offered before unfamiliar equipment is used. Sharing makes "
        "costly tools accessible while encouraging people to learn together.",
        "Education",
    ),
    PracticePassage(
        "A Safer Password",
        "A strong password should be difficult for strangers to guess and "
        "easy for its owner to manage securely. A password manager can "
        "create a different phrase for each account, so one exposed login "
        "does not unlock everything. Adding extra verification provides "
        "another barrier when a service supports it.",
        "Technology",
    ),
    PracticePassage(
        "The First Snowfall",
        "The first snow covered the park benches before dawn. By breakfast, "
        "children had drawn tracks across the fresh surface, and a grounds "
        "keeper cleared the path near the bus stop. The white landscape "
        "looked peaceful, but careful steps were still needed where the "
        "pavement turned icy.",
    ),
    PracticePassage(
        "The Evening Checklist",
        "Before closing the studio, Mei checks that the windows are shut, "
        "the tools are stored, and tomorrow's materials are ready. She "
        "keeps the list short enough to follow even after a busy day. "
        "Once the final box is marked, she can leave work behind instead "
        "of trying to remember every unfinished detail.",
    ),
    PracticePassage(
        "A Bowl of Soup",
        "The soup began with onions softening slowly in a heavy pot. "
        "Carrots and lentils followed, along with enough broth to cover "
        "them. While it simmered, I set out bread and washed the cutting "
        "board. A simple meal can feel generous when the cook makes time "
        "to share it.",
    ),
)


_GENERAL_PASSAGES = (
    PracticePassage(
        "The Quiet Corner Shop",
        "At the end of Alder Street, a small shop opens before the first bus "
        "arrives. Its owner stacks oranges in a wooden crate and places a "
        "chalkboard beside the door. Regulars stop for bread, but some come "
        "just to ask whether the rain will last. On Thursday, a child left a "
        "drawing at the counter; by evening, it was pinned near the window. "
        "The shop is not remarkable for its size or its stock. Its welcome "
        "comes from the steady attention given to people who pass through. "
        "A familiar greeting can make an ordinary errand feel like part of "
        "a shared neighborhood.",
        "General",
    ),
    PracticePassage(
        "Crossing at Dawn",
        "Before sunrise, the bridge belongs mostly to cyclists and delivery "
        "vans. A caretaker unlocks the gate while gulls circle above the "
        "river. On the eastern bank, a baker wheels a cart toward the market; "
        "on the western side, a nurse finishes a night shift. Their journeys "
        "overlap for only a few minutes, yet the bridge connects routines "
        "that would otherwise remain separate. A strip of pale light appears "
        "behind the warehouses, and the water begins to reflect it. By the "
        "time traffic grows louder, the morning has already brought dozens "
        "of quiet crossings. Each traveler carries a different purpose, "
        "but everyone shares the same narrow path.",
        "General",
    ),
    PracticePassage(
        "Measuring a Good Day",
        "When Elias began keeping a daily journal, he expected to record "
        "major events. Instead, he wrote about a repaired chair, a warm "
        "conversation, and the first tomatoes from the balcony. These details "
        "were easier to remember than the busy hours between them. After a "
        "month, he noticed that his best days were not always the ones with "
        "the most completed tasks. A short walk at lunch or an unhurried "
        "meal often changed how the evening felt. His notebook did not offer "
        "a formula for happiness. It helped him pay attention to what gave "
        "a day its character, so he could make room for more of those "
        "ordinary, sustaining moments.",
        "General",
    ),
    PracticePassage(
        "A Borrowed Umbrella",
        "Nina found the umbrella beside the community hall door just as "
        "clouds gathered over the square. A paper label said it belonged "
        "to no one in particular and could be borrowed by anyone caught "
        "without cover. She carried it to the bus stop, where an older man "
        "was shielding a paper parcel with his coat. They walked together "
        "under the wide blue canopy until the rain softened. The next "
        "morning, Nina returned the umbrella to its hook and added a small "
        "note thanking whoever had left it. The arrangement was simple, "
        "but it worked because people treated a shared object with care. "
        "Someone else would need it before the week was over.",
        "General",
    ),
    PracticePassage(
        "The Weekend Boat",
        "The little ferry makes four trips each Saturday, carrying walkers "
        "across the inlet to a trail that begins beyond the reeds. Its "
        "captain checks the tide chart before loading bicycles and picnic "
        "bags. On calm mornings, passengers can see smooth stones under the "
        "clear water; when the wind rises, the crossing takes longer and "
        "everyone holds the rail. A family once brought a kite that was "
        "too large to unfold on deck, so they waited until they reached "
        "the open beach. No one minds the slow schedule. The short journey "
        "is part of the outing, giving people time to notice the shoreline "
        "and leave the noise of town behind.",
        "General",
    ),
    PracticePassage(
        "Choosing a Seat",
        "The waiting room has twelve chairs, but people rarely choose one "
        "at random. Some sit near the window to watch the street, while "
        "others prefer a place close to the door. A father leaves space "
        "beside him for a child who is still outside; a woman moves her "
        "bag so a visitor can sit down. Small choices make the room easier "
        "to share. During a long delay, the receptionist brings water and "
        "explains which appointments are running late. Nobody can shorten "
        "the wait, yet a little information reduces uncertainty. By the "
        "time the next name is called, strangers have exchanged quiet "
        "smiles and learned how the afternoon is unfolding.",
        "General",
    ),
    PracticePassage(
        "Window on the Courtyard",
        "From her kitchen window, Amara can see the courtyard gate, the "
        "bicycle rack, and a narrow strip of sky. Each season changes the "
        "view. In spring, a neighbor puts pots of herbs along the wall; "
        "in autumn, leaves gather where the paving stones meet. The window "
        "also reveals small acts that might otherwise go unnoticed: a "
        "parcel carried upstairs for someone with full hands, or a child "
        "waiting until a cat has finished drinking from its bowl. Amara "
        "does not watch constantly. Still, the familiar view reminds her "
        "that shared places depend on attention. A clean step, a held gate, "
        "or a returned watering can helps the courtyard feel welcoming.",
        "General",
    ),
    PracticePassage(
        "The Last Bus Home",
        "At ten minutes past midnight, the final bus leaves the station "
        "with its interior lights glowing against the dark road. A student "
        "reviews notes in the back row, while a cook rests a bag of clean "
        "uniforms beside the window. The driver follows a route learned "
        "over many seasons, slowing at a corner where the pavement floods "
        "after heavy rain. Few people speak, but the journey is not lonely. "
        "Each passenger is carried through a city that is briefly quiet "
        "and strangely open. At the last stop, the driver waits until the "
        "doors close and checks the empty seats. Then the bus turns toward "
        "the depot, ready to begin again before the morning rush.",
        "General",
    ),
    PracticePassage(
        "A Patient Gardener",
        "Milo planted beans in a row beside the fence and marked the dates "
        "on a card. For several days, nothing changed. He watered the soil "
        "gently and resisted the urge to dig for the seeds. When the first "
        "green shoots appeared, he added a simple frame for them to climb. "
        "A week of dry weather followed, so he shifted the watering to "
        "early morning when less moisture would evaporate. The plants did "
        "not grow at the same pace, and one never emerged at all. Milo "
        "kept the empty place rather than replacing it immediately; the "
        "space reminded him that care cannot control every result. By "
        "summer, the fence was covered in leaves and small white flowers.",
        "General",
    ),
    PracticePassage(
        "The Community Noticeboard",
        "The noticeboard outside the laundrette is covered with useful "
        "messages. Someone offers a table for collection, another person "
        "advertises a weekend music lesson, and the local council posts "
        "a change to rubbish pickup. The owner keeps a box of drawing pins "
        "near the entrance so notices can be updated without leaving holes "
        "in the wooden frame. Old papers are removed each month, but a "
        "handwritten thank-you often stays longer than planned. People "
        "read the board while waiting for a machine or checking the weather. "
        "It is not a complete record of neighborhood life. It does show "
        "how small needs and offers can meet when information is easy "
        "to share.",
        "General",
    ),
    PracticePassage(
        "A Map Drawn by Hand",
        "The children drew a map of the walk from their apartment to the "
        "playground. They included the bakery with its striped awning, a "
        "drinking fountain, and the corner where a friendly dog usually "
        "waited. The drawing did not follow exact scale, but every turn "
        "made sense to someone who knew the route. Their grandmother added "
        "a mark for the bench where she rested on warm days. Together, they "
        "noticed how many useful places fit within a few blocks. Later, "
        "they compared the hand-drawn map with a street map on a phone. "
        "The digital version was precise; the family version carried "
        "memories and practical clues that coordinates could not show.",
        "General",
    ),
    PracticePassage(
        "The Second Cup",
        "After the morning rush, the café becomes a quiet place to pause. "
        "A delivery driver sets his gloves beside a mug, and two friends "
        "compare plans for a weekend walk. The barista remembers that one "
        "customer prefers a small second cup rather than a refill, so she "
        "brings it without interrupting the conversation. Outside, a "
        "street cleaner sweeps fallen leaves into a neat line along the "
        "curb. The room is not silent; spoons tap against cups and the "
        "coffee machine releases a short hiss. Still, the pace has changed. "
        "People who were hurrying now look up from their phones. A modest "
        "break can reset attention, especially when it is shared without "
        "any need to fill every moment with talk.",
        "General",
    ),
    PracticePassage(
        "The Repair Queue",
        "At the repair counter, a kettle waits beside a clock with a loose "
        "hand and a radio that only works when its cable is bent. Each item "
        "has a tag describing the problem and the owner's best time for "
        "collection. The technician checks the simplest causes first, "
        "because a clean contact or tightened screw may be all that is "
        "needed. Customers sometimes expect a quick answer, but careful "
        "inspection takes time. While they wait, a volunteer explains how "
        "to keep dust out of a fan and how to store a spare battery safely. "
        "Not every object can be repaired economically. Even so, people "
        "leave with a clearer idea of what failed and how to make the "
        "next purchase last longer.",
        "General",
    ),
    PracticePassage(
        "A Neighbor's Package",
        "When a parcel arrived for the apartment upstairs, Ravi carried it "
        "inside before the afternoon rain began. The name on the label was "
        "familiar, although he had spoken with the neighbor only twice. "
        "He left a note by the lift and continued preparing dinner. A few "
        "minutes later, there was a knock at the door. The neighbor thanked "
        "him and mentioned that the package contained a replacement part "
        "for a broken stroller. They talked about the building's narrow "
        "steps and agreed to help carry it down the next morning. A small "
        "favor created an easy reason to speak again. In a shared building, "
        "trust often grows through practical gestures rather than formal "
        "introductions.",
        "General",
    ),
    PracticePassage(
        "A Clear Morning Routine",
        "Before leaving home, Lena checks the weather, fills a water bottle, "
        "and places her keys in the same ceramic dish. The routine is short "
        "enough to survive a busy morning, yet it prevents several small "
        "delays. She keeps an extra cloth bag beside the door for groceries "
        "and a paper list for errands that cannot wait until later. If one "
        "step is missed, she does not start the whole sequence again; she "
        "simply checks what remains. This makes the habit practical instead "
        "of strict. On days when she has more time, Lena adds a few minutes "
        "to water the plants. A dependable start does not make every day "
        "predictable, but it leaves more attention for what changes.",
        "General",
    ),
    PracticePassage(
        "The Lost Glove",
        "A red wool glove lay on the low wall beside the playground. It "
        "was too small for an adult and still warm from someone's pocket. "
        "Mina placed it on the park noticeboard, where a bright color would "
        "be easy to spot. An hour later, a child returned with a parent "
        "and pointed to the empty space on the wall. The glove was waiting "
        "near the posted map. The child thanked Mina, then ran back toward "
        "the swings with both hands covered. No one made a ceremony of "
        "the return. The small object mattered because the weather was "
        "turning cold, and its owner had been worried. A public place works "
        "better when people look after things that belong to one another.",
        "General",
    ),
    PracticePassage(
        "An Afternoon at the Pool",
        "The public pool opens its shallow lane to families after lunch. "
        "A lifeguard checks the depth markers and reminds visitors to walk "
        "near the wet tiles. At first, the children splash close to the "
        "steps, while their grandparents sit beneath a canvas shade. Later, "
        "a swimming instructor offers a floating board to anyone who wants "
        "to practice kicking. The lesson is optional, and nobody is hurried "
        "into deeper water. By mid-afternoon, the sun has shifted behind "
        "the roof and the pool feels cooler. A final whistle signals a "
        "short break for cleaning. Families gather towels, refill bottles, "
        "and compare plans for the walk home. Exercise, rest, and safety "
        "all have a place in the same ordinary visit.",
        "General",
    ),
    PracticePassage(
        "The Baker's Delivery",
        "Every Friday, a bakery sends a basket of warm rolls to the care "
        "home around the corner. The driver takes the back entrance because "
        "the front path is often busy with visitors. A kitchen worker "
        "checks the order against a short list and sets aside a few plain "
        "rolls for residents who avoid seeds. The delivery began as a "
        "one-time favor during a holiday, then became part of the weekly "
        "routine. The basket returns empty, but a note sometimes comes "
        "back with it. Residents mention which flavors they enjoyed or "
        "suggest a new one. The arrangement connects two small teams and "
        "turns a regular errand into something people look forward to.",
        "General",
    ),
    PracticePassage(
        "A Small Kindness",
        "At the station entrance, a traveler struggled to fold a stroller "
        "while holding a sleeping baby. A passerby offered to carry the "
        "bag, then waited until the family had reached the lift. The help "
        "took less than a minute, and the two people exchanged only a few "
        "words. Still, the parent remembered it later while describing "
        "the trip to a friend. Kindness does not always require a plan or "
        "a special occasion. It often begins with noticing that someone "
        "is managing too much at once. The traveler who helped continued "
        "on to work, unaware that the gesture had changed the tone of a "
        "difficult morning. Small acts can travel farther than their "
        "makers expect.",
        "General",
    ),
    PracticePassage(
        "The Museum Steps",
        "The broad stone steps outside the town museum serve as a meeting "
        "place when the weather is mild. People sit there to eat lunch, "
        "wait for friends, or read the small map handed out at the entrance. "
        "A caretaker sweeps grit from the corners each morning and checks "
        "that the handrail is secure. One step has a shallow groove worn "
        "by decades of feet, though no sign explains its history. Visitors "
        "sometimes pause to trace its curve before going inside. The "
        "building holds carefully labeled objects, but its threshold is "
        "part of public life too. A museum can welcome people before they "
        "buy a ticket, simply by making its entrance a comfortable place "
        "to stop.",
        "General",
    ),
    PracticePassage(
        "Keeping a Travel Journal",
        "During a short train trip, Omar wrote down the names of stations "
        "and one detail he noticed at each stop. At the coast, a red crane "
        "stood beside a row of fishing boats. Inland, a field had been "
        "divided by fresh lines of fence. He did not try to record every "
        "conversation or view. Instead, the notes gave him a few points "
        "to remember when the journey was over. Later, he added ticket "
        "stubs and a small drawing of the station clock. The journal was "
        "not a guide for other travelers; it belonged to this particular "
        "day. A few precise observations can bring a trip back more clearly "
        "than a page of general impressions.",
        "General",
    ),
    PracticePassage(
        "The New Crossing",
        "For years, residents used a narrow path beside the railway to "
        "reach the riverside park. After a new crossing opened, the walk "
        "became safer for wheelchairs, bicycles, and families with small "
        "children. The engineers added a low ramp, bright markings, and "
        "lights that turn on as evening approaches. On opening day, an "
        "older resident tested the route with her walking frame while "
        "two students rode slowly behind her. They all reached the park "
        "at nearly the same time. The structure is not large, but it "
        "changes who can use the path comfortably. A useful crossing "
        "does more than connect two places; it makes the space between "
        "them available to more people.",
        "General",
    ),
    PracticePassage(
        "The Shared Picnic Table",
        "A picnic table in the small park has one uneven leg, so the "
        "grounds crew placed a flat wooden wedge beneath it. The repair "
        "is temporary, but it keeps cups from sliding while a longer fix "
        "is arranged. At lunchtime, a courier shares the table with two "
        "office workers and a parent feeding a toddler. Each group leaves "
        "space for the next person and carries away its own wrappers. "
        "Nobody owns the table, which is why the simple rules matter. "
        "The park stays pleasant when visitors treat shared furniture "
        "with the same care they would give a chair at home. Small public "
        "amenities become valuable through ordinary, considerate use.",
        "General",
    ),
    PracticePassage(
        "The Long Route Home",
        "After the main road closed for repairs, Sofia took a longer route "
        "home through the old neighborhood. She passed a mural she had "
        "never noticed and a courtyard where children were learning to "
        "skip rope. A shopkeeper had placed a bowl of water outside for "
        "dogs, and a sign nearby explained that the pavement was being "
        "cleaned. The detour added fifteen minutes, so Sofia adjusted "
        "her plan and called ahead rather than hurrying. By the time she "
        "reached her building, she had learned which streets stayed shaded "
        "in the afternoon. An inconvenience can reveal useful details "
        "when there is time to observe. The next day, she chose the same "
        "route by choice.",
        "General",
    ),
    PracticePassage(
        "Listening to Rain",
        "Rain began while the family was clearing the dinner table. Instead "
        "of turning on the television, they opened the window a few inches "
        "and listened from the dry side of the room. Water tapped on the "
        "metal ledge, ran along the gutter, and made a soft rush through "
        "the courtyard drain. Their youngest child tried to identify "
        "each sound before the others did. A passing car changed the "
        "rhythm briefly, then the steady patter returned. The conversation "
        "drifted from weather to plans for the next morning. Nothing "
        "unusual happened, but the pause made the evening feel less hurried. "
        "Sometimes a familiar sound is enough to bring attention back "
        "to the present.",
        "General",
    ),
    PracticePassage(
        "A Weekend Picnic",
        "The group chose a picnic site near the orchard, where a line of "
        "trees offered shade after noon. Everyone brought one item, but "
        "they agreed not to prepare an elaborate meal. There was bread, "
        "cheese, sliced fruit, and a jar of olives that had traveled in "
        "a padded bag. Before eating, they checked that the path remained "
        "clear for other visitors. A sudden gust scattered napkins, and "
        "two people chased them before they reached the creek. After lunch, "
        "the children counted fallen apples while the adults folded the "
        "blanket. They carried their rubbish back to the marked bins. "
        "A relaxed outing depends on simple preparation and respect for "
        "the place that makes it possible.",
        "General",
    ),
    PracticePassage(
        "The Spare Key",
        "When the building manager replaced the front lock, every resident "
        "received a new key and a clear instruction about the old one. "
        "Marta labeled hers with a small colored thread rather than a "
        "name or address. She kept a spare with a trusted neighbor who "
        "lived on the same floor. They agreed to return it promptly after "
        "any use and to call before entering the other's apartment. The "
        "arrangement had already helped once, when Marta returned from "
        "a trip and discovered her key was in a coat she had left at work. "
        "Practical trust combines generosity with sensible boundaries. "
        "A spare key is useful, but a clear agreement makes the favor "
        "comfortable for everyone.",
        "General",
    ),
    PracticePassage(
        "The Open Window",
        "On mild evenings, the upstairs neighbor opens a window that faces "
        "the shared garden. From there, she can hear the fountain and "
        "the quiet conversation of people walking home. One night, she "
        "noticed that the garden lights had not come on. She sent a brief "
        "message to the caretaker, who found a tripped switch near the "
        "shed. The next evening, the path was lit again. The window "
        "provides more than fresh air; it keeps a small part of community "
        "life within earshot. The neighbor does not need to supervise "
        "the garden. She simply notices when something familiar changes "
        "and passes the information to someone who can help.",
        "General",
    ),
    PracticePassage(
        "The Corner Fountain",
        "The stone fountain at the corner has a button that sticks in cold "
        "weather. A caretaker checks it each morning and wipes away leaves "
        "that gather around the drain. On warm days, children stop to fill "
        "small bottles before continuing to the playground. A cyclist uses "
        "the lower spout, which is easier to reach without removing a helmet. "
        "The fountain is simple, but its two heights serve different "
        "visitors. A notice explains that the water is safe to drink and "
        "asks people not to wash muddy shoes in the basin. One small repair "
        "keeps the fixture useful through changing seasons. Its steady flow "
        "is an ordinary comfort that people notice most when it is missing.",
        "General",
    ),
)


_TECHNOLOGY_PASSAGES = (
    PracticePassage(
        "A Quiet Server Room",
        "The server room is cooler than the office and much quieter than "
        "visitors expect. Rows of machines blink behind locked cabinet doors, "
        "while fans move warm air toward ceiling vents. A technician checks "
        "temperature readings before opening a panel, then records the "
        "equipment number in a maintenance log. The room has a backup power "
        "supply, but that does not make every failure harmless. Staff test "
        "alarms, inspect cables, and keep a clear path to the exit. Good "
        "maintenance is mostly uneventful: it prevents small warning signs "
        "from becoming outages. When the monitoring screen shows a sudden "
        "rise in heat, the team can trace the source before nearby systems "
        "are affected.",
        "Technology",
    ),
    PracticePassage(
        "Updating an Operating System",
        "The laptop displayed a notice that a security update was ready. "
        "Before installing it, Priya saved her work and checked that the "
        "charger was connected. The update included fixes for several "
        "reported weaknesses as well as a small change to the settings "
        "menu. Installation took longer than expected, so she left the "
        "computer plugged in rather than forcing a restart. Afterward, "
        "she checked that her documents and accessibility preferences "
        "were still present. Updates can improve reliability, but a calm "
        "routine makes them less disruptive. The notice also reminded her "
        "to install future patches from the system settings, not from "
        "unexpected links in a message.",
        "Technology",
    ),
    PracticePassage(
        "The Search Index",
        "A search box can answer quickly only if the underlying index is "
        "current. In the archive, new reports arrive throughout the day, "
        "and each one must be scanned for titles, dates, and useful terms. "
        "The index stores those references so a reader does not have to "
        "open every file in turn. It does not store meaning perfectly; "
        "a phrase written in an unusual way may be harder to find. The "
        "team therefore tests common questions and checks whether recent "
        "documents appear in the results. When an update is complete, "
        "they compare the index with a small sample of source records. "
        "Fast search depends on careful preparation that users rarely "
        "see.",
        "Technology",
    ),
    PracticePassage(
        "Mapping a Wi-Fi Dead Zone",
        "At the far end of the house, video calls often froze even though "
        "the router was working normally. Sam walked through each room "
        "with a signal meter on a phone and noted where the connection "
        "weakened. A thick chimney and a metal filing cabinet blocked more "
        "signal than the hallway wall. He moved the router to an open shelf "
        "near the centre of the building, then repeated the measurements "
        "at different times of day. The change improved most rooms without "
        "adding another device. A map of signal strength helped separate "
        "a coverage problem from a service outage. Measuring first saved "
        "money and made the eventual fix easier to explain.",
        "Technology",
    ),
    PracticePassage(
        "A Camera's Exposure Sensor",
        "Before taking a photograph indoors, the camera measures how much "
        "light reaches its sensor. A bright window and a shaded face can "
        "confuse a simple automatic setting, so the photographer checks "
        "the preview and adjusts the exposure. Increasing the shutter time "
        "may brighten the image, although movement can make the subject "
        "blur. A wider aperture gathers more light but changes how much "
        "of the scene stays in focus. The sensor offers a useful starting "
        "point rather than a final decision. By comparing a few test "
        "frames, the photographer can choose a balance that preserves "
        "detail in both the room and the view outside.",
        "Technology",
    ),
    PracticePassage(
        "A Screen Reader's Route",
        "A screen reader speaks the labels and controls that a sighted user "
        "might scan visually. On a well-structured page, headings form "
        "a clear outline and buttons announce their purpose. If a graphic "
        "has no description, the software may report only that an image "
        "exists. A designer can improve the experience by adding concise "
        "alternative text and checking the page with a keyboard. During "
        "testing, a volunteer listens for confusing order or repeated "
        "announcements. Accessibility is not a special layer added after "
        "the design; it is part of how information is organized. Small "
        "changes to labels and focus order can make a service usable "
        "without sight.",
        "Technology",
    ),
    PracticePassage(
        "The Backup Battery",
        "A backup battery gives a router enough power to stay online during "
        "a short interruption. The building manager checks its indicator "
        "once a month and replaces the unit when its capacity falls below "
        "the recommended level. The device does not keep every appliance "
        "running, so a label lists which outlets it supports. During a "
        "planned test, the manager disconnects the main supply and confirms "
        "that the network remains available. A brief rehearsal reveals "
        "loose plugs and unclear instructions before an actual outage. "
        "Preparedness is most useful when people understand the limits "
        "of their equipment. The battery is one part of a plan, not a "
        "promise that nothing can go wrong.",
        "Technology",
    ),
    PracticePassage(
        "The Home Router",
        "When a new router arrived, the family resisted plugging it in "
        "without reading the setup card. They chose a network name that "
        "did not reveal their address and created a long, unique password. "
        "The device was placed on an open shelf rather than behind the "
        "television, where walls and electronics could weaken its signal. "
        "After setup, they checked which devices were connected and removed "
        "an old tablet they no longer used. A router quietly links many "
        "parts of a home, from work laptops to lights and speakers. "
        "Reviewing its settings every so often helps keep that connection "
        "both useful and appropriately private.",
        "Technology",
    ),
    PracticePassage(
        "A Data Center Cooling Loop",
        "Inside a data center, cooling equipment removes heat produced by "
        "computers that run around the clock. Sensors measure temperature "
        "at several points because one average reading can hide a warm "
        "aisle. Engineers adjust airflow and inspect filters before raising "
        "the cooling level, which would consume extra energy. On a cool "
        "morning, outside air may help, but humidity must remain within "
        "safe limits. The control system records each change so operators "
        "can compare results over time. Reliable computing depends on "
        "more than processors and network cables; the surrounding "
        "environment matters too. Efficient cooling protects equipment "
        "while limiting unnecessary power use. "
        "Operators compare readings from warm and cool aisles before adjusting fan speeds.",
        "Technology",
    ),
    PracticePassage(
        "Version Control History",
        "The project team keeps its source files in a version control "
        "system. Each change includes a short message explaining why it "
        "was made, and related work is grouped into a branch for review. "
        "When a new feature causes a problem, developers can compare the "
        "recent history and identify what changed. The record is not a "
        "substitute for thoughtful testing, but it makes collaboration "
        "safer. Before merging a branch, a reviewer checks the difference "
        "rather than relying only on the author's summary. Clear history "
        "helps future maintainers understand the reasoning behind a line "
        "of code, even after the original team has moved on.",
        "Technology",
    ),
    PracticePassage(
        "The Printer Queue",
        "A shared printer received twenty copies of a document after one "
        "person accidentally selected the wrong setting. The office "
        "assistant paused the queue before the pages began to pile up "
        "and asked the sender to confirm the required number. Together, "
        "they removed the duplicate job and printed a single test sheet. "
        "The preview showed that the final column would otherwise have "
        "been cut off. A queue gives users a chance to change or cancel "
        "work before paper is used. It also makes busy periods easier "
        "to manage, provided people name their files clearly and collect "
        "finished pages promptly. "
        "They corrected the saved preset to prevent the same layout error on later reports.",
        "Technology",
    ),
    PracticePassage(
        "A Public Transit App",
        "The transit app showed two possible routes to the museum. One "
        "was faster on paper, but it required a transfer at a station "
        "where the lift was temporarily out of service. The other route "
        "took eight minutes longer and offered step-free access throughout. "
        "Mira selected the second option and saved the departure time "
        "for later. The map refreshed when a bus was delayed, although "
        "she checked the station sign as well. Digital guidance is "
        "helpful when it explains its assumptions and offers choices. "
        "A route should work for the person traveling, not just for "
        "an abstract estimate of speed. "
        "The extra eight minutes mattered less than knowing each transfer had step-free access.",
        "Technology",
    ),
    PracticePassage(
        "Encrypted Messages",
        "The volunteer group uses an encrypted messaging service to discuss "
        "private contact details. Encryption protects the content while "
        "it travels between devices, but members still need to choose "
        "carefully who can join the conversation. They verify new contacts "
        "through a known channel and avoid forwarding sensitive notes "
        "to unrelated groups. A lock symbol alone cannot prove that a "
        "message is trustworthy; a scam can arrive through a secure "
        "connection too. The group also agrees when information should "
        "be deleted. Good privacy depends on technical safeguards and "
        "sensible habits working together. Each person has a role in "
        "protecting what the team shares.",
        "Technology",
    ),
    PracticePassage(
        "The Firmware Update",
        "A sensor on the greenhouse door began reporting that it was open "
        "even when the latch was secure. The manufacturer had released "
        "a firmware update that corrected a known reading error. The "
        "technician checked the model number, downloaded the update from "
        "the official support page, and followed the documented sequence. "
        "Power remained connected throughout the installation. After "
        "a restart, the sensor was tested several times with the door "
        "both open and closed. Firmware runs inside a device and can "
        "affect its basic behavior, so an update deserves more care than "
        "a casual application install. A verified patch restored "
        "confidence in the greenhouse alarm.",
        "Technology",
    ),
    PracticePassage(
        "A Solar-Powered Sensor",
        "A small sensor at the nature reserve records water depth throughout "
        "the day. Its solar panel charges a battery that stores enough "
        "energy for cloudy intervals, while the device sends readings "
        "at scheduled times to save power. A ranger inspects the mount "
        "after storms and clears mud from the panel. The recorded values "
        "help staff notice when a footpath may flood, but they are checked "
        "against a simple measuring stick before a closure is announced. "
        "Remote equipment extends observation into places that are "
        "difficult to visit often. It still needs maintenance and "
        "human judgment to turn measurements into useful decisions.",
        "Technology",
    ),
    PracticePassage(
        "Sorting a Photo Archive",
        "The historical society scanned thousands of photographs from "
        "local families. Volunteers added dates, locations, and names "
        "only when the information could be confirmed from a note or "
        "another record. They used consistent file names so the images "
        "could be searched without opening them one by one. A photograph "
        "with an uncertain date was marked as approximate rather than "
        "assigned a guess. The archive keeps a high-resolution original "
        "and a smaller copy for the public catalog. Organization protects "
        "the collection from becoming a folder of anonymous pictures. "
        "Careful metadata helps future researchers discover connections "
        "without overstating what the evidence proves. "
        "Visitors can browse the catalog by neighborhood, decade, or photographer.",
        "Technology",
    ),
    PracticePassage(
        "A Useful Spreadsheet Formula",
        "The club treasurer used a spreadsheet to track monthly expenses. "
        "A formula added each category automatically, but the totals "
        "looked unusually high after a new row was inserted. She checked "
        "the formula range and found that it ended above the latest "
        "entries. Instead of copying a number from an old report, she "
        "expanded the range and compared the result with a calculator. "
        "Spreadsheets are powerful because a small change can update many "
        "figures at once. That same convenience makes it important to "
        "inspect assumptions and test formulas with known values. A clear "
        "label beside each total helps another volunteer understand "
        "what the number includes.",
        "Technology",
    ),
    PracticePassage(
        "The Browser's Reading Mode",
        "A long article on a busy website was difficult to follow because "
        "menus, advertisements, and side panels competed for attention. "
        "The browser's reading mode removed most of those elements and "
        "presented the text with adjustable spacing. Asha increased the "
        "font size and saved the article to read during her commute. "
        "The simplified view did not always preserve charts or interactive "
        "examples, so she returned to the original page when those details "
        "mattered. Reading tools can reduce distraction, but they do not "
        "replace the source or guarantee that its claims are accurate. "
        "A comfortable layout makes careful reading easier; judgment "
        "still belongs to the reader.",
        "Technology",
    ),
    PracticePassage(
        "Testing a Voice Assistant",
        "The library tested a voice assistant at its information desk "
        "to see whether visitors could ask about opening hours. Staff "
        "tried different accents, quiet speech, and questions asked from "
        "a few steps away. The device answered simple requests correctly "
        "but confused two nearby branch names. A librarian added a clear "
        "text display and kept a printed directory within reach. Voice "
        "interfaces can be convenient when hands are occupied, yet they "
        "should offer another way to get the same information. Testing "
        "with varied speakers revealed limitations that a quiet setup "
        "could not show. The team recorded the results before deciding "
        "whether to expand the trial.",
        "Technology",
    ),
    PracticePassage(
        "The Barcode Scanner",
        "At the food pantry, volunteers scan barcodes as boxes arrive. "
        "The scanner records an item and its best-before date, allowing "
        "staff to rotate stock before anything is overlooked. Some donated "
        "goods have damaged labels, so a volunteer enters their details "
        "manually and marks the record for a second check. The system "
        "does not decide which family receives each package; it helps "
        "the team see what is available. During a busy delivery, a "
        "misread code can create a false count, which is why the daily "
        "inventory is compared with the shelves. Technology is useful "
        "when it supports a clear process and leaves room to correct "
        "mistakes.",
        "Technology",
    ),
    PracticePassage(
        "An Offline Map",
        "Before hiking beyond mobile coverage, Elena downloaded a map "
        "of the reserve to her phone. She checked that the file included "
        "the trail junctions and the road back to the visitor centre. "
        "A paper map stayed in her pack as a backup, and she noted the "
        "time when the group began walking. The phone's location marker "
        "worked without a network connection because it used satellite "
        "signals, though the screen still needed battery power. At each "
        "junction, the group compared the map with trail signs instead "
        "of following the marker blindly. Preparation made the route "
        "easier to manage, but attention to the landscape remained "
        "essential.",
        "Technology",
    ),
    PracticePassage(
        "The Translation Tool",
        "A neighborhood clinic added a translation tool to its appointment "
        "website. Visitors could choose a language and read instructions "
        "about bringing identification or arriving early. A nurse reviewed "
        "the translated wording with a fluent colleague because a literal "
        "phrase can sound confusing or even change the meaning. The tool "
        "helped with common directions, while sensitive conversations "
        "still used a qualified interpreter. Patients were invited to "
        "report unclear sentences through a short form. Digital translation "
        "can widen access when its limits are understood. Clear language "
        "is a shared responsibility between the service, the reviewer, "
        "and the person receiving the information. "
        "Staff reviewed translations whenever clinic procedures or hours changed.",
        "Technology",
    ),
    PracticePassage(
        "Calibrating a 3D Printer",
        "The first object from the workshop's 3D printer had a rough base "
        "and a corner that lifted from the plate. Before changing the "
        "design, Noor checked whether the build surface was level and "
        "clean. She printed a small calibration shape, measured its "
        "dimensions, and compared them with the model. The nozzle needed "
        "a slight adjustment, while the room's draft was cooling one "
        "edge too quickly. A successful print depends on settings, "
        "materials, and conditions that are easy to overlook. The team "
        "wrote down the changes so the next user would not repeat the "
        "same tests. A small calibration print saved time and material.",
        "Technology",
    ),
    PracticePassage(
        "A Digital Accessibility Check",
        "Before launching its new website, the museum tested it with "
        "keyboard controls and a screen reader. A volunteer noticed that "
        "the menu could be opened but not closed without a mouse. Another "
        "test found that two buttons had identical labels despite doing "
        "different things. The design team corrected the focus order "
        "and wrote more specific names, then invited the volunteer to "
        "check again. Automated tools caught missing descriptions, but "
        "they could not judge whether the instructions made sense. "
        "Accessibility improves through repeated testing with people "
        "who use different ways to navigate. A short review before release "
        "prevented barriers from reaching visitors.",
        "Technology",
    ),
    PracticePassage(
        "The Local Network",
        "A small studio connected its computers to a local network so "
        "staff could share a printer and a folder of approved images. "
        "The administrator gave each person an individual account rather "
        "than using one password for the whole room. Guest devices joined "
        "a separate network with limited access. When a new laptop was "
        "added, the team checked that it received the correct permissions "
        "before copying files. A network makes collaboration convenient, "
        "but convenience should not mean that every device can reach "
        "every resource. Clear access rules reduce accidental changes "
        "and make troubleshooting easier when a connection stops working. "
        "Regular reviews ensured access still matched each person's role.",
        "Technology",
    ),
    PracticePassage(
        "A Weather Dashboard",
        "The town's weather dashboard combines readings from several "
        "stations, but the map marks each source separately. After a "
        "storm, one sensor reported a sudden temperature drop that "
        "did not match nearby measurements. An operator checked the "
        "instrument and found that a branch had shaded it for much of "
        "the afternoon. The reading was flagged rather than silently "
        "removed. Residents could still see the overall forecast while "
        "understanding where the data came from. A clear dashboard helps "
        "people act on information without mistaking every number for "
        "certainty. Good presentation includes both useful summaries "
        "and honest notes about limitations. "
        "After the branch was removed, the operator compared the sensor with nearby stations before clearing the flag.",
        "Technology",
    ),
    PracticePassage(
        "Recovering a Deleted File",
        "A designer deleted a folder while clearing space on a shared "
        "computer. She stopped saving new files and contacted the support "
        "team, who checked the recycle area and the scheduled backup. "
        "The latest copy was from the previous evening, so a few morning "
        "changes had to be recreated from notes. The recovery process "
        "worked because the project had been stored in the managed folder "
        "rather than on a temporary desktop. Staff updated their guide "
        "to explain which locations were backed up and how long deleted "
        "items remained available. Recovery tools are helpful, but "
        "consistent storage habits make a complete restoration much "
        "more likely.",
        "Technology",
    ),
    PracticePassage(
        "The Code Deployment",
        "The team planned a software release for a quiet hour after "
        "customer support closed. Before deployment, they ran tests, "
        "reviewed the change list, and confirmed that a previous version "
        "could be restored if needed. One person watched system health "
        "while another checked the user-facing pages. The new feature "
        "worked, but an unexpected delay appeared in a report that used "
        "older data. They paused the rollout, corrected the query, and "
        "repeated the checks. A careful release plan does not prevent "
        "every problem; it makes problems easier to spot and reverse. "
        "After the fix, the team documented what they had learned. "
        "Customers received an update once the release passed its final checks.",
        "Technology",
    ),
    PracticePassage(
        "A Smart Thermostat",
        "The apartment thermostat lowered the heat while everyone was "
        "away and warmed the rooms shortly before they returned. At first, "
        "the schedule started too early, so the family compared energy "
        "use with the times they actually arrived. They changed the setting "
        "by fifteen minutes and left a manual control available for "
        "unexpected cold evenings. A smart device can automate a routine, "
        "but its schedule should reflect real habits rather than an ideal "
        "week. The family also reviewed what data the device stored and "
        "limited access to the household account. Comfort and efficiency "
        "both improved once the settings were understood. "
        "A month later, they checked the energy report to see whether the later start reduced use.",
        "Technology",
    ),
    PracticePassage(
        "The Shared Document",
        "Three volunteers edited a shared document while preparing a "
        "festival guide. One person updated the bus times, another checked "
        "the list of accessible entrances, and a third corrected the "
        "spelling of performers' names. Comments helped them ask questions "
        "without overwriting one another's work. Before publishing, the "
        "coordinator accepted the agreed changes and saved a read-only "
        "copy for the public website. Shared editing is efficient when "
        "participants know which draft is current and who has final "
        "approval. A short naming convention prevented last year's "
        "confusion between files called final, final-new, and final-final. "
        "The coordinator assigned an editor to each section and set a review deadline.",
        "Technology",
    ),
    PracticePassage(
        "The Battery Health Report",
        "A field tablet began losing power halfway through an inspection. "
        "The technician opened its battery report and compared the "
        "estimated capacity with the original specification. The battery "
        "had aged, but a background process was also preventing the "
        "screen from sleeping. After adjusting the settings, the tablet "
        "lasted longer, though the team still ordered a replacement pack. "
        "A health report cannot predict the exact moment a battery will "
        "fail. It can reveal a steady decline and support better planning. "
        "The technician recorded the device number and scheduled another "
        "check rather than waiting for the next field visit to expose "
        "the problem.",
        "Technology",
    ),
    PracticePassage(
        "A Safer Software Update",
        "An email claimed that a familiar application needed an urgent "
        "update and included a download button. Malik did not click it. "
        "He opened the application's settings directly and found that "
        "no update was listed. The support page explained that genuine "
        "releases were announced in the program itself. He forwarded "
        "the suspicious message to the service desk, which confirmed "
        "that several colleagues had received the same note. Software "
        "updates are important, but urgency is not proof of authenticity. "
        "Using the built-in update channel helped Malik install legitimate "
        "patches while avoiding an unknown file that could have exposed "
        "his account. "
        "He reminded colleagues to verify future alerts through the same trusted route.",
        "Technology",
    ),
    PracticePassage(
        "Training a Simple Model",
        "The research group trained a small model to sort photographs "
        "of leaves into broad health categories. They began with images "
        "that had been labeled by two botanists, then kept a separate "
        "set for evaluation. The first results looked promising until "
        "the team noticed that many unhealthy leaves had been photographed "
        "on the same blue table. The model had learned a background "
        "clue instead of the leaf features they cared about. They added "
        "examples from different settings and tested again. A model's "
        "score is meaningful only when the examples resemble the situations "
        "where it will be used. Careful data selection matters as much "
        "as the algorithm.",
        "Technology",
    ),
    PracticePassage(
        "A Reliable Video Call",
        "Before the remote interview began, the host tested the microphone "
        "and shared a short agenda with the guest. The meeting link opened "
        "a waiting room so participants could join without interrupting "
        "the conversation. When the connection dropped, both people "
        "rejoined using the telephone number in the invitation. They "
        "continued without losing the notes already shared in the chat. "
        "A video call depends on equipment, but preparation reduces the "
        "effect of ordinary failures. Muting when not speaking and "
        "allowing a pause for delay made the exchange easier to follow. "
        "The host sent a concise summary afterward so no decision was "
        "lost when the screens closed.",
        "Technology",
    ),
    PracticePassage(
        "The Library Catalog",
        "The library's online catalog lets readers search by title, author, "
        "subject, or a few remembered words. A new volunteer tested it "
        "with books that had recently moved to a different shelf. She "
        "found that the records were correct but one location label had "
        "not been updated. The catalog team fixed the entry and added "
        "a step to the weekly shelf check. Search results are only as "
        "useful as the information behind them. Readers can request a "
        "book online, but a clear status tells them whether it is ready "
        "for collection. Good cataloging connects people with materials "
        "without requiring them to understand how the database works.",
        "Technology",
    ),
    PracticePassage(
        "A Sensor on the Trail",
        "A motion sensor near the trail entrance counts visitors without "
        "recording images or names. Park staff compare the daily totals "
        "with manual counts during quiet periods to make sure the device "
        "is working. When a branch swings in front of the sensor, it "
        "can register false movement, so the mount is placed above the "
        "lowest leaves. The figures help managers decide when to empty "
        "bins and whether a popular path needs another sign. They do "
        "not explain why people visit or how long they stay. Data can "
        "support planning when its limits are made clear and privacy "
        "is considered from the beginning.",
        "Technology",
    ),
    PracticePassage(
        "The Open Source Patch",
        "A developer noticed that a small open source tool displayed "
        "dates incorrectly when a computer used a different calendar "
        "setting. She read the contribution guide, reproduced the issue, "
        "and added a test that failed before her change. The maintainers "
        "asked her to explain how the fix affected older versions. After "
        "a brief discussion, she revised the patch and documented the "
        "new behavior. The review took longer than writing the code, "
        "but the conversation helped make the change safer for users "
        "she would never meet. Open collaboration works best when reports "
        "are specific and improvements are shared with care. "
        "The test also helped maintainers detect the same calendar issue later.",
        "Technology",
    ),
    PracticePassage(
        "The Help Desk Ticket",
        "A clear help desk ticket tells support staff what happened, "
        "when it began, and what the user has already tried. Jordan "
        "included the name of the report, the time of the error, and "
        "a screenshot with private details hidden. The technician could "
        "then check the relevant log instead of asking several rounds "
        "of questions. They discovered that a scheduled update had changed "
        "a permission setting. The fix was simple once the cause was "
        "known. Good issue reports are not about using technical language; "
        "they are about sharing useful observations in a safe and organized "
        "way. "
        "Jordan received confirmation that the corrected permission restored access.",
        "Technology",
    ),
    PracticePassage(
        "The Device Inventory",
        "The school maintains a list of tablets, chargers, and projectors "
        "so staff can prepare lessons without searching every cupboard. "
        "Each device has a label that matches its record, and the inventory "
        "notes whether it needs repair or a software update. During the "
        "annual check, a teacher found two chargers that had been placed "
        "in the wrong room. The correction saved time during the next "
        "class. An inventory is useful only when changes are recorded "
        "as they happen. The school reviews the list after equipment "
        "moves, rather than relying on someone's memory at the end of "
        "the year. "
        "Teachers can reserve working equipment before preparing a lesson.",
        "Technology",
    ),
    PracticePassage(
        "A Clear Error Message",
        "When the booking form failed, it displayed a code that made "
        "sense only to the development team. Users did not know whether "
        "their request had been saved or should be entered again. The "
        "designer changed the message to explain the issue in plain "
        "language and added a safe way to retry. A log still recorded "
        "the technical details for support staff, but the public screen "
        "no longer exposed them. Error messages are part of the service, "
        "not an afterthought. A useful explanation reduces duplicate "
        "requests and helps people decide what to do next without "
        "guessing. "
        "The screen also confirmed whether the original request had been saved.",
        "Technology",
    ),
    PracticePassage(
        "The Quiet Notification",
        "The health application used to send a sound for every reminder, "
        "even when a user was in a meeting. Its designers added a quiet "
        "option that grouped routine notices and left urgent alerts "
        "visible. During testing, participants chose different schedules "
        "depending on work, sleep, and family responsibilities. The team "
        "made the setting easy to change rather than asking everyone "
        "to follow one default. Notifications can help people remember "
        "important tasks, but too many interruptions weaken attention. "
        "A respectful system gives users control over timing and makes "
        "the difference between a reminder and an emergency clear. "
        "The trial log recorded how often each reminder interrupted an activity.",
        "Technology",
    ),
    PracticePassage(
        "A Digital Field Notebook",
        "Rangers used a tablet to record trail conditions, but the device "
        "could not always connect beneath the forest canopy. The notebook "
        "app stored observations locally and synchronized them when the "
        "team returned to the visitor centre. Each entry included a "
        "time, location, and a short description of the issue. Photos "
        "were optional because the team wanted the notes to remain quick "
        "to enter while walking. A paper card stayed in the pack for "
        "emergencies. Digital tools made reports easier to search later, "
        "while an offline mode kept the work moving where coverage was "
        "limited. "
        "They flagged two washed-out trail sections for the ranger planning the next maintenance visit.",
        "Technology",
    ),
)


_BUSINESS_PASSAGES = (
    PracticePassage(
        "The First Customer",
        "On opening morning, the owner of the new repair studio arrived "
        "before sunrise to sweep the floor and arrange the tools. The first "
        "customer came in carrying a radio that had belonged to her father. "
        "She did not expect a quick fix; she wanted to know whether the "
        "crackling sound could be traced before ordering a replacement. "
        "The owner asked when the problem began and wrote down the details "
        "before examining the case. They agreed on a price for the inspection "
        "and a time to discuss the result. That careful beginning established "
        "a better relationship than an extravagant launch could have. "
        "A business earns trust one clear conversation at a time.",
        "Business",
    ),
    PracticePassage(
        "A Useful Invoice",
        "The invoice from the catering company listed each service in "
        "plain language. It separated food, delivery, and equipment rental, "
        "then showed the deposit already paid and the balance still due. "
        "A note explained that the final guest count could be adjusted "
        "until Tuesday. When the office manager spotted a charge for an "
        "extra table, she contacted the vendor with the event number "
        "and a copy of the signed order. The vendor checked the record "
        "and corrected the total the same afternoon. A clear invoice "
        "helps both sides notice errors before they become disagreements. "
        "Good records make payment easier and leave time for the work "
        "that matters.",
        "Business",
    ),
    PracticePassage(
        "Planning a Delivery Route",
        "The flower shop delivers arrangements to homes, offices, and "
        "a hospital across town. Each morning, the driver checks the "
        "addresses, delivery windows, and any notes about a side entrance. "
        "A road closure changed the usual route, so the dispatcher grouped "
        "nearby stops and moved the hospital visit earlier. The plan saved "
        "fuel without asking the driver to rush. One customer was not "
        "home, and the instructions allowed the bouquet to be left with "
        "a neighbor. A good route balances distance with the promises "
        "made to customers. The team reviews delays afterward and updates "
        "its map when construction changes the streets again.",
        "Business",
    ),
    PracticePassage(
        "The Seasonal Menu",
        "The café changes one section of its menu when local vegetables "
        "come into season. This month, the cook tested a soup with squash "
        "and lentils, then asked staff to taste it during a quiet shift. "
        "They suggested a little more lemon and a smaller portion for "
        "the lunch special. The manager checked ingredient costs before "
        "setting the price and made sure the kitchen could prepare it "
        "without slowing other orders. The new dish appeared on a board "
        "near the entrance with a note about its ingredients. A seasonal "
        "menu gives regular customers something new while helping the "
        "business use produce when it is plentiful.",
        "Business",
    ),
    PracticePassage(
        "A Fair Refund Policy",
        "A clear refund policy tells customers what to expect before "
        "they make a purchase. The outdoor shop accepts unused equipment "
        "within thirty days and allows a longer period for products that "
        "arrive damaged. Staff ask for a receipt when possible, but they "
        "can search by order number if the paper copy is missing. One "
        "customer returned a tent after a zipper failed on its first "
        "trip. The manager arranged a replacement and sent the faulty "
        "item to the supplier for inspection. Fair policies protect "
        "buyers without leaving employees to invent rules at the counter. "
        "When exceptions are needed, recording the reason keeps decisions "
        "consistent.",
        "Business",
    ),
    PracticePassage(
        "The Weekly Sales Review",
        "Each Monday, the shop owner reviews the previous week's orders "
        "with the two people who manage the counter. They look at totals "
        "by day, the items customers asked for but could not find, and "
        "the number of returns. A rainy weekend explains why outdoor "
        "gear moved slowly, while an unexpected school event increased "
        "demand for notebooks. The figures do not tell the whole story, "
        "so staff add short notes about unusual circumstances. The meeting "
        "ends with one practical action, such as ordering more popular "
        "sizes or adjusting a display. Reviewing information regularly "
        "helps a small business respond before a problem becomes a pattern.",
        "Business",
    ),
    PracticePassage(
        "A Team Handoff",
        "The evening crew at the hotel leaves a brief handoff for the "
        "morning staff. It lists rooms awaiting inspection, a delivery "
        "expected before breakfast, and a guest who requested a quieter "
        "room if one becomes available. Names and times are checked "
        "before the note is saved in the shared log. A phone call handles "
        "anything urgent; the written record covers routine follow-up. "
        "This division prevents important details from being lost during "
        "a busy shift change. The incoming supervisor reads the note "
        "before opening the desk and asks a question when an instruction "
        "is unclear. A reliable handoff gives the next team a useful "
        "starting point.",
        "Business",
    ),
    PracticePassage(
        "A New Supplier",
        "The bakery needed a second flour supplier because the usual "
        "delivery had become less reliable. The owner compared product "
        "specifications, delivery days, minimum order sizes, and the "
        "procedure for reporting a damaged sack. A sample batch was "
        "baked before any large order was placed. The new flour produced "
        "a slightly darker loaf, which customers enjoyed, but it required "
        "a small change to the water ratio. The owner shared that detail "
        "with the kitchen team and updated the recipe sheet. Choosing "
        "a supplier involves more than finding a lower price; quality "
        "and dependable communication affect the finished product. "
        "The owner reviewed quality after the first month of regular deliveries.",
        "Business",
    ),
    PracticePassage(
        "The Project Estimate",
        "Before renovating the studio, the contractor prepared an estimate "
        "that separated materials, labor, and optional work. The client "
        "could see which items were fixed and which depended on opening "
        "the old wall. A note described the expected schedule and the "
        "steps needed before workers arrived. When the client asked about "
        "a different floor finish, the contractor priced it as a separate "
        "choice rather than hiding the cost in the total. Estimates "
        "are not guarantees against every surprise, but clear assumptions "
        "make later decisions easier. Both sides signed the scope before "
        "ordering supplies, reducing the chance of confusion once the "
        "room was out of use.",
        "Business",
    ),
    PracticePassage(
        "The Busy Reception Desk",
        "At the medical centre, the reception desk manages arrivals, "
        "phone calls, and questions from people who may be worried. "
        "A short checklist helps staff confirm names and appointment "
        "times without speaking private information aloud. When two "
        "patients arrived at once, the receptionist greeted both and "
        "explained that one form needed a few more minutes. A sign pointed "
        "to a quieter place where someone could ask for assistance. "
        "Good service does not mean pretending that a queue is empty. "
        "It means giving people accurate information and treating each "
        "person with respect. The desk team reviews common questions "
        "so signs and forms can be improved.",
        "Business",
    ),
    PracticePassage(
        "A Thoughtful Follow-Up",
        "After a consultation, the landscape designer sent the client "
        "a brief summary of the choices they had discussed. It included "
        "the plant list, the areas that needed shade, and the date when "
        "a revised estimate would be ready. The message did not repeat "
        "the entire conversation or pressure the client to decide "
        "immediately. A week later, the client replied with a photograph "
        "of a tree they hoped to keep. That detail changed the planting "
        "plan, so the designer acknowledged it and explained the next "
        "step. A useful follow-up helps people remember decisions and "
        "invites corrections before work begins. Courtesy and clarity "
        "can make a long project easier to manage.",
        "Business",
    ),
    PracticePassage(
        "The Shift Schedule",
        "The café manager prepares the staff schedule two weeks ahead "
        "so employees can plan appointments and family responsibilities. "
        "She records availability first, then makes sure each shift has "
        "enough trained people for opening, lunch, and closing tasks. "
        "A staff member requested a change after a class was moved, "
        "and a colleague agreed to exchange days. The manager updated "
        "the shared copy and confirmed the swap with both employees. "
        "A schedule cannot meet every preference, but an open process "
        "makes constraints visible. The team checks it again before "
        "the weekend, when customer numbers usually rise and an extra "
        "person may be needed at the counter.",
        "Business",
    ),
    PracticePassage(
        "The Product Label",
        "A small soap maker redesigned its label after customers asked "
        "which ingredients came from local farms. The new version lists "
        "the contents in a readable type size, gives the maker's contact "
        "details, and explains how to store the bar between uses. The "
        "designer left enough space for a batch number that can be traced "
        "if a question arises. Before printing hundreds of copies, "
        "the team wrapped a sample around the package and checked that "
        "the text remained visible. A label serves both practical and "
        "informational purposes. It should help a buyer understand what "
        "is inside without making claims the business cannot support.",
        "Business",
    ),
    PracticePassage(
        "A Warehouse Count",
        "The outdoor equipment warehouse counts a different section "
        "of stock each week instead of closing for one large annual "
        "inventory. Two workers compare the shelf quantity with the "
        "computer record and note items that are reserved for customer "
        "orders. When a box of lanterns appeared short, they checked "
        "the returns area and found several units waiting for inspection. "
        "The record was corrected only after the items were examined. "
        "Regular counts reveal misplaced goods while the details are "
        "still easy to trace. The team also labels shelves clearly, "
        "so a new employee can put deliveries in the right place without "
        "guessing.",
        "Business",
    ),
    PracticePassage(
        "A Loan for the Workshop",
        "The furniture maker wanted a larger workshop, but moving "
        "required equipment, a deposit, and several weeks of reduced "
        "production. Before meeting a lender, she prepared a cash-flow "
        "forecast and listed the costs that would not change if sales "
        "were slower than expected. She also asked the landlord about "
        "repairs and the length of the lease. The discussion helped "
        "her compare the new space with the option of sharing a studio "
        "nearby. The decision was not made from one number alone. "
        "A realistic plan gave her clearer questions and helped the "
        "lender understand how the business would manage the transition. "
        "She reviewed the documents before deciding whether to sign.",
        "Business",
    ),
    PracticePassage(
        "Planning a Workshop",
        "The consulting team planned a half-day workshop for a client "
        "who wanted to improve its delivery process. They wrote one "
        "specific goal, invited people from dispatch and customer service, "
        "and sent a short pre-reading rather than a thick report. The "
        "room layout left space for small groups to sketch the current "
        "route. During the session, a warehouse worker pointed out a "
        "handoff that managers had not seen. The facilitator recorded "
        "ideas without promising that every suggestion would be used. "
        "A useful workshop creates a shared picture of the problem "
        "and agrees on next steps. Preparation and follow-up matter "
        "as much as the hours spent together.",
        "Business",
    ),
    PracticePassage(
        "The Quarterly Budget",
        "At the start of each quarter, the arts centre compares its "
        "budget with the calendar of planned events. Rental income is "
        "strong in spring, while heating costs rise during winter "
        "performances. The finance coordinator marks confirmed expenses "
        "separately from estimates and explains any large change in "
        "a short note. One grant arrived later than expected, so the "
        "director delayed a nonessential purchase rather than relying "
        "on funds that were not yet available. A budget is a planning "
        "tool, not a prediction that every month will unfold exactly "
        "as expected. Reviewing it regularly gives the centre time "
        "to adjust responsibly. The coordinator shared updates before commitments changed.",
        "Business",
    ),
    PracticePassage(
        "The Service Agreement",
        "Before the maintenance company began work, both sides reviewed "
        "a short service agreement. It described which equipment was "
        "included, how emergency calls would be handled, and what "
        "information the client needed to provide. The agreement also "
        "listed the review date and explained how either party could "
        "request a change. One clause used unfamiliar language, so "
        "the client asked for a plain explanation before signing. "
        "The company rewrote the sentence without changing its meaning. "
        "Clear terms help people understand their responsibilities "
        "and reduce disagreement later. A signed document is most useful "
        "when everyone can explain what it says. Both parties kept a dated copy.",
        "Business",
    ),
    PracticePassage(
        "A Customer's Question",
        "A customer called the bicycle store to ask whether a repaired "
        "wheel would be ready before a weekend trip. The service advisor "
        "checked the work order rather than promising a time from memory. "
        "One replacement part had arrived, but the mechanic still needed "
        "to test the spokes under load. The advisor explained the remaining "
        "step and offered to call as soon as the test was complete. "
        "The customer appreciated a realistic answer more than a quick "
        "guess. Later that afternoon, the wheel passed inspection and "
        "was ready for collection. Accurate updates help a business "
        "build confidence, especially when a schedule changes.",
        "Business",
    ),
    PracticePassage(
        "The Product Recall",
        "A toy maker received reports that a small wheel could detach "
        "from one batch of wooden trucks. The company paused shipments "
        "and asked its retailer to identify the affected lot numbers. "
        "A notice explained how customers could return the toys and "
        "receive a replacement or refund. Staff kept a record of each "
        "response without collecting information they did not need. "
        "The production team then examined the fastener and changed "
        "its inspection process before restarting the line. A recall "
        "is disruptive, but prompt, specific communication can reduce "
        "risk and confusion. The company shared what it knew and updated "
        "the notice as more evidence became available.",
        "Business",
    ),
    PracticePassage(
        "A New Hire's First Week",
        "During a new employee's first week at the print shop, the "
        "supervisor paired each training task with time to practice. "
        "The new hire learned how orders were checked, where paper "
        "was stored, and whom to contact when a machine showed an "
        "error. Rather than handing over a thick manual on the first "
        "morning, the team introduced procedures as they became relevant. "
        "At the end of each day, the supervisor asked which instructions "
        "were still unclear. The employee's questions revealed that "
        "one label on the supply shelf was outdated. A thoughtful "
        "introduction helps a colleague contribute safely and gives "
        "the team a chance to improve its own documentation.",
        "Business",
    ),
    PracticePassage(
        "A Clear Job Posting",
        "The community theatre needed a part-time box office assistant. "
        "Its first job notice listed the schedule, main duties, pay "
        "range, and the person who would answer questions. It also "
        "explained which experience was essential and which skills "
        "could be learned after hiring. The director removed vague "
        "phrases that might discourage qualified applicants who had "
        "gained experience outside a formal office. Applications "
        "could be submitted by email or on paper at the theatre. "
        "A clear posting saves time for applicants and the hiring "
        "team alike. People can decide whether the role fits before "
        "they prepare an application. The theatre reviewed the notice with current staff.",
        "Business",
    ),
    PracticePassage(
        "The Shared Work Plan",
        "The renovation crew used a shared work plan to coordinate "
        "electricians, painters, and delivery staff. Each section named "
        "the task, the person responsible, and what needed to happen "
        "before work could begin. A delivery of tiles moved by a day, "
        "so the supervisor shifted the painting schedule to avoid "
        "leaving workers idle. The change was posted in one place "
        "and sent to everyone affected. A plan cannot remove every "
        "delay, but it can make dependencies visible. The crew reviewed "
        "progress at the end of each shift and updated only the items "
        "that had changed, keeping the document useful rather than "
        "overloaded.",
        "Business",
    ),
    PracticePassage(
        "The Storefront Sign",
        "The owner of a corner bakery replaced a faded sign with a "
        "simple board showing opening hours and the day's bread. "
        "She chose letters large enough to read from the pavement "
        "and avoided placing important details behind a parked bicycle. "
        "A small arrow pointed to the accessible entrance around "
        "the side of the building. Before ordering a permanent sign, "
        "she displayed a paper version for several days and asked "
        "customers whether anything was confusing. Their feedback "
        "led to a clearer closing time and a note about holiday hours. "
        "A storefront sign is a brief conversation with people passing "
        "by; useful information matters more than decoration.",
        "Business",
    ),
    PracticePassage(
        "The Delayed Shipment",
        "A shipment of replacement parts did not arrive on the promised "
        "Tuesday. The operations lead checked the carrier's tracking "
        "page, then contacted the supplier to confirm whether the "
        "package had left the warehouse. It was waiting at a regional "
        "depot because a label had been damaged. The supplier arranged "
        "a corrected label and gave the customer a revised delivery "
        "window. Meanwhile, the repair shop contacted people whose "
        "appointments might be affected rather than leaving them "
        "to discover the delay themselves. A late shipment cannot "
        "always be prevented, but a timely update gives everyone "
        "a chance to adjust plans. The revised arrival time went on the shared schedule.",
        "Business",
    ),
    PracticePassage(
        "The Price Comparison",
        "The purchasing assistant compared three offers for office "
        "chairs. One quote had the lowest price but charged separately "
        "for delivery and assembly; another included a longer warranty. "
        "She placed the same quantities and service requirements beside "
        "each total so the team could compare like with like. A sample "
        "chair was tested by employees of different heights before "
        "the order was approved. The final choice was not the cheapest "
        "or most expensive. It provided the features staff needed "
        "at a cost the budget could support. Careful comparison turns "
        "a list of prices into a more useful decision. The assistant saved the terms for future comparisons.",
        "Business",
    ),
    PracticePassage(
        "The Meeting Agenda",
        "The project lead sent an agenda the day before the client "
        "meeting. It listed two decisions that required approval, "
        "a brief progress update, and time for questions. Background "
        "documents were linked beside the relevant item so participants "
        "could review them without searching their inbox. At the meeting, "
        "the group spent less time repeating old information and more "
        "time discussing a change to the delivery date. The note taker "
        "recorded the decision and the person responsible for updating "
        "the schedule. A short agenda does not guarantee a good "
        "conversation, but it helps people arrive prepared and leave "
        "with clear next steps.",
        "Business",
    ),
    PracticePassage(
        "The Training Record",
        "The workshop manager keeps a training record for equipment "
        "that requires special instruction. The sheet notes which "
        "machines an employee has used, who demonstrated the safe "
        "procedure, and when a refresher may be needed. After a new "
        "sander arrived, each operator practiced on scrap wood before "
        "working on a customer order. One person asked for another "
        "demonstration of the dust collector, so the manager arranged "
        "a short session. A record is not proof that someone remembers "
        "every detail forever. It helps supervisors see where support "
        "is due and makes training consistent across shifts. After the refresher, the manager noted its date beside each operator's equipment record.",
        "Business",
    ),
    PracticePassage(
        "The Client Brief",
        "Before designing a new sign for the ferry terminal, the agency "
        "prepared a short client brief. It described who needed the "
        "information, where the sign would be placed, and which details "
        "could not be omitted. The terminal staff added that travelers "
        "often read it while carrying bags, so the type needed to "
        "be large and the wording direct. The designer asked about "
        "lighting and viewing distance before drawing options. A "
        "good brief does not solve the design problem by itself. "
        "It gives the team a shared set of constraints and reduces "
        "the risk of polishing an idea that cannot work in the space.",
        "Business",
    ),
    PracticePassage(
        "The Community Credit Union",
        "The credit union's new branch held an open afternoon for "
        "residents who wanted to learn about its services. Staff "
        "explained how members could access statements, ask about "
        "fees, and arrange a conversation in a private room. A local "
        "organizer requested translated leaflets, while another visitor "
        "asked whether the entrance could accommodate a mobility "
        "scooter. The manager wrote down both suggestions and gave "
        "a clear date for follow-up. A financial service should be "
        "understandable before someone agrees to use it. Listening "
        "to practical questions helps a branch make its information "
        "more accessible. The manager added both requests to the branch's access review and gave residents a date for an update.",
        "Business",
    ),
    PracticePassage(
        "The Delivery Receipt",
        "When the restaurant received a delivery of vegetables, the "
        "cook compared each crate with the order sheet. Two boxes "
        "were missing, and one contained a different variety of "
        "tomatoes. The driver checked the receipt before leaving "
        "and noted the discrepancy for the supplier. The kitchen "
        "stored the usable produce first, then called to arrange "
        "a credit for the missing items. A signed receipt creates "
        "a shared record of what arrived, but it is worth checking "
        "the contents while a correction is still easy. Accurate "
        "receiving protects inventory and keeps the day's menu "
        "from relying on ingredients that are not there.",
        "Business",
    ),
    PracticePassage(
        "A Better Queue",
        "The repair shop's waiting line often blocked the doorway "
        "during lunch. Staff watched where people stood and discovered "
        "that customers waiting only to collect an item were mixed "
        "with those starting a new repair. They added two clear signs "
        "and marked a separate collection point beside the counter. "
        "The change shortened the visible line, though the team still "
        "served people in the order they arrived within each group. "
        "A staff member asked visitors whether the signs made sense "
        "before printing permanent versions. Small adjustments to "
        "a service layout can save time without asking employees "
        "to work faster or customers to guess where they belong.",
        "Business",
    ),
    PracticePassage(
        "A Vendor's Promise",
        "The event supplier promised to deliver chairs by nine, "
        "but the schedule depended on a truck returning from another "
        "venue. The coordinator asked for a confirmation the evening "
        "before and received a realistic arrival window instead "
        "of a guarantee. She arranged a small reserve of folding "
        "chairs in case the truck was late. On the morning, the "
        "driver called when traffic slowed near the bridge. The "
        "venue team moved its setup tasks and greeted the delivery "
        "when it arrived. A promise is most useful when it includes "
        "clear expectations and early notice if circumstances change. "
        "Both teams worked from the same updated plan.",
        "Business",
    ),
    PracticePassage(
        "Planning for Busy Season",
        "The garden centre expects its busiest weeks when customers "
        "begin preparing outdoor spaces in spring. Months ahead, "
        "the manager checks last year's sales, talks with suppliers, "
        "and reviews the storage space available for soil and pots. "
        "She orders popular items early but avoids filling every "
        "aisle with stock that may not sell. Staff availability "
        "is planned alongside deliveries, because a large shipment "
        "needs people to unload it safely. Weather can still change "
        "demand, so the plan includes a weekly review. Preparation "
        "does not remove uncertainty; it gives the business more "
        "options when the season unfolds differently. A weekly stock report helped staff respond before popular items ran out.",
        "Business",
    ),
    PracticePassage(
        "The Return on a Repair",
        "A restaurant owner considered replacing a refrigerated "
        "display case after it began making a rattling sound. The "
        "technician found a worn fan and estimated the repair cost "
        "before ordering a part. The owner compared that price with "
        "the cost of a new case, including delivery and the time "
        "needed to install it. The repair was less expensive and "
        "the equipment still met the shop's needs, so she approved "
        "the work. The technician also explained how to clean the "
        "air intake to reduce strain on the fan. A repair can protect "
        "cash and avoid waste when the equipment remains suitable. The restaurant scheduled a follow-up inspection before its next busy weekend.",
        "Business",
    ),
    PracticePassage(
        "The Team's Daily Review",
        "At the end of each shift, the fulfilment team spends ten "
        "minutes checking completed orders and unresolved questions. "
        "They review a short list rather than debating every task "
        "from the day. One package was held because its address "
        "needed confirmation, and another customer had requested "
        "a different delivery entrance. The next shift could see "
        "both items and knew who would follow up. The review also "
        "revealed that a packing label was hard to read under the "
        "warehouse lights. A small change to the label stock was "
        "tested the following morning. Brief, consistent reviews "
        "help teams learn while the details are still fresh.",
        "Business",
    ),
    PracticePassage(
        "The Workshop Estimate",
        "A cabinet maker visited the customer's home before quoting "
        "a fitted bookcase. She measured the wall, checked where "
        "the heating pipe ran, and asked which shelves would hold "
        "heavy reference books. The estimate listed timber, finishing "
        "work, installation, and an allowance for adjustments after "
        "the first fitting. The customer chose a simpler edge detail "
        "to keep the project within budget. Both sides reviewed "
        "the dimensions before the materials were ordered. A careful "
        "estimate begins with questions, because a precise price "
        "depends on understanding how the finished work will be used. A dimensioned sketch gave the customer a clear reference before the timber was cut.",
        "Business",
    ),
    PracticePassage(
        "The Bookshop's Orders",
        "The independent bookshop takes special orders for readers "
        "looking for older titles. When a request arrives, the bookseller "
        "checks several distributors and tells the customer how long "
        "delivery may take. A rare edition might be available only "
        "in used condition, so photographs are shared before payment "
        "is requested. One reader asked for a book as a gift and "
        "needed it before a birthday. The bookseller found a nearby "
        "copy and arranged a collection time. Keeping a clear order "
        "record prevents requests from disappearing among daily "
        "sales. Personal service works best when promises are tracked "
        "as carefully as stock. The bookseller noted the collection date and called when the book arrived.",
        "Business",
    ),
    PracticePassage(
        "The Closing Checklist",
        "At closing time, the cinema supervisor checks the ticket "
        "counter, locks the storage room, and confirms that the "
        "last screening has ended. The checklist names each task "
        "and leaves a space for exceptions, such as a late customer "
        "who needs assistance. A new employee suggested moving "
        "the alarm check to the top because it was easy to forget "
        "after counting receipts. The supervisor tested the revised "
        "order for a week and found that it matched the actual "
        "routine better. A checklist should support people's memory, "
        "not force them through steps that no longer make sense. "
        "Regular review keeps it practical.",
        "Business",
    ),
)


_EDUCATION_PASSAGES = (
    PracticePassage(
        "The Chalkboard Map",
        "The geography teacher drew a rough map of the school grounds "
        "on the board and asked the class to add landmarks from memory. "
        "One student marked the garden near the library, while another "
        "remembered a covered walkway that was missing from the first "
        "version. They compared their drawing with a measured plan and "
        "noticed how perspective changed the distance between buildings. "
        "The exercise was not about artistic skill. It showed that maps "
        "are selective representations, built for a particular purpose. "
        "The class revised its symbols and added a key so another group "
        "could read the drawing. A clear map helps people navigate "
        "because its maker has decided what information matters.",
        "Education",
    ),
    PracticePassage(
        "A Better Study Group",
        "Four classmates met after school to prepare for a biology "
        "quiz. Instead of reading the chapter aloud in turns, they "
        "each brought one question that had been difficult to answer. "
        "One person explained how roots absorb water; another drew "
        "a diagram of the process and asked the group to label it. "
        "When they disagreed, they checked the textbook rather than "
        "voting on whose memory seemed strongest. The session stayed "
        "focused because everyone had a role and the meeting ended "
        "at an agreed time. A study group works best when members "
        "explain ideas in their own words, listen carefully, and "
        "notice what still needs review.",
        "Education",
    ),
    PracticePassage(
        "Reading a Primary Source",
        "The history class examined a letter written by a shopkeeper "
        "during a long railway strike. Students underlined details "
        "about prices and deliveries, then asked what the writer "
        "could not have known at the time. The letter described "
        "one street, not the whole city, so the class compared it "
        "with a newspaper report and a council record. Each source "
        "used different language and served a different audience. "
        "The teacher asked students to separate direct evidence "
        "from later interpretation. Reading a primary source takes "
        "patience because familiar words may have had a different "
        "meaning in another period. Context helps readers make "
        "careful claims rather than quick assumptions.",
        "Education",
    ),
    PracticePassage(
        "The Geography Table",
        "A table in the classroom held soil samples from the coast, "
        "the river plain, and a nearby hill. Students examined grain "
        "size with hand lenses and recorded color, moisture, and "
        "texture before guessing where each sample came from. Their "
        "first guesses were not always correct. A map and a short "
        "description of local weather helped them reconsider the "
        "evidence. The teacher explained that soil forms through "
        "many processes and that one sample cannot describe an entire "
        "region. The class labeled each container with a location "
        "and collection date so it could be used again. Direct "
        "observation gave the lesson a detail that a diagram alone "
        "could not provide.",
        "Education",
    ),
    PracticePassage(
        "The Demonstration Jar",
        "To show how sediment settles, the teacher filled a clear "
        "jar with water and a spoonful of garden soil. Students "
        "predicted whether the largest grains would sink first "
        "or remain near the surface. After the jar was shaken, "
        "the class watched layers form at different speeds. A few "
        "fine particles stayed suspended, so the teacher asked "
        "what might happen if the water were left undisturbed "
        "overnight. The demonstration made an abstract process "
        "visible, but it simplified the conditions found in a "
        "real stream. Students wrote both the observation and "
        "the limitation in their notebooks. A good model raises "
        "new questions as well as answering an old one.",
        "Education",
    ),
    PracticePassage(
        "A Geometry Walk",
        "The class took a short walk around the school to look "
        "for geometric shapes in everyday structures. They found "
        "triangles beneath a stair rail, parallel lines on a "
        "window frame, and a circle in the pattern of a drain "
        "cover. One student photographed a shadow that made "
        "a rectangle appear slanted. Back in the room, they "
        "sketched the examples and described which properties "
        "remained unchanged when the viewing angle shifted. "
        "The walk connected formal terms with objects students "
        "already knew. It also showed that measuring a shape "
        "requires deciding where its edges begin and end. "
        "Mathematics became easier to discuss when the class "
        "could point to a shared example.",
        "Education",
    ),
    PracticePassage(
        "The Class Debate",
        "For a class debate about extending the school day, each "
        "team had to present evidence for its position and then "
        "summarize the strongest point made by the other side. "
        "Students researched transport schedules, after-school "
        "activities, and the length of the current timetable. "
        "During the discussion, the moderator paused when several "
        "people began speaking at once and reminded them to address "
        "the argument rather than the speaker. Some students changed "
        "their view after hearing about families who relied on "
        "the existing bus time. The goal was not to declare a "
        "winner. Practicing respectful disagreement helped the "
        "class distinguish a persuasive claim from a loud one.",
        "Education",
    ),
    PracticePassage(
        "Researching a Local River",
        "A group of students studied how the river changed between "
        "the town bridge and the wetland reserve. They used public "
        "maps to mark bends, footpaths, and places where storm drains "
        "entered the water. A local naturalist explained that the "
        "river's appearance could change quickly after rain, so "
        "the group compared notes from several visits. They did "
        "not collect water samples without permission; instead, "
        "they photographed the banks from marked viewpoints. "
        "At school, the students arranged their observations on "
        "a timeline and listed questions that remained unanswered. "
        "Local research begins with curiosity, but reliable "
        "conclusions require records gathered with care. "
        "On each visit, they photographed the same bank section so later changes could be compared.",
        "Education",
    ),
    PracticePassage(
        "The Language Exchange",
        "During lunch, students who were learning different languages "
        "met in the library for a conversation exchange. Each person "
        "brought a topic that was easy to describe, such as a favorite "
        "meal or a route to school. When someone could not find a "
        "word, a partner offered a phrase and waited while it was "
        "practiced. The group kept a notebook of expressions that "
        "did not translate directly. A teacher visited once a week "
        "to answer questions about grammar, but most of the time "
        "students learned by listening to one another. The exchange "
        "made mistakes feel like part of the process rather than "
        "a reason to stop speaking.",
        "Education",
    ),
    PracticePassage(
        "The Field Notebook for Birds",
        "During a walk through the reserve, the class recorded birds "
        "that could be identified without disturbing them. Each "
        "entry included the time, location, weather, and a short "
        "description of behavior. A student heard a call near the "
        "reed bed but did not see the bird, so she marked the "
        "identification as uncertain. The teacher praised the note "
        "because it separated what was heard from what was guessed. "
        "Back in class, the group compared its records with a "
        "regional guide and learned that several species shared "
        "similar calls. Field notes are useful when they preserve "
        "small details and make uncertainty visible. Good science "
        "does not require pretending to know more than the evidence.",
        "Education",
    ),
    PracticePassage(
        "The Timeline in the Hall",
        "The school displayed a timeline of the neighborhood in "
        "the main hall. Students selected events from old photographs, "
        "oral histories, and public records, then discussed where "
        "the sources disagreed. One family remembered a market "
        "opening in a different year from the date printed in "
        "a newspaper archive. The class added a note explaining "
        "that the records described a preview and an official "
        "opening on separate days. Labels included a date and "
        "a brief source reference, so visitors could ask where "
        "each detail came from. The display changed as new evidence "
        "was found. A timeline can organize history while still "
        "showing that accounts may need revision.",
        "Education",
    ),
    PracticePassage(
        "Feedback Before Revision",
        "Before revising their essays, students exchanged drafts "
        "and answered three questions about each other's work. "
        "They identified the main point, noted one place where "
        "the evidence was convincing, and asked about a sentence "
        "that was hard to follow. The writer chose which suggestions "
        "to use and explained why. This approach kept feedback "
        "specific without turning the reader into an editor who "
        "rewrote every paragraph. One student discovered that "
        "a fact she considered obvious needed a source for readers "
        "outside the class. Revision took longer than spell-checking, "
        "but the final argument was clearer. Useful feedback helps "
        "a writer see how a draft works for someone else.",
        "Education",
    ),
    PracticePassage(
        "Practicing a Scale",
        "The music teacher asked the orchestra to play a scale "
        "slowly before rehearsing the full piece. Students listened "
        "for uneven notes and watched the conductor's hand for "
        "a steady pulse. A violinist noticed that her fingers "
        "tensed near the highest notes, so she practiced that "
        "small passage separately. The group repeated the scale "
        "at a comfortable pace, then increased the speed only "
        "when the sound remained clear. Practice was not a race "
        "to finish the page. It gave each player time to notice "
        "what changed between attempts. A short, focused exercise "
        "made the later rehearsal more confident. "
        "Students recorded which fingering helped them keep the difficult notes even.",
        "Education",
    ),
    PracticePassage(
        "A Lesson with Clay",
        "In the art room, students made small bowls from clay "
        "and compared how different tools shaped the surface. "
        "A wooden rib smoothed one wall, while a loop tool left "
        "a narrow groove. The instructor demonstrated how to "
        "support the base so it would not collapse as the sides "
        "were raised. Each student labeled the work before it "
        "went onto the drying shelf. One bowl developed a crack, "
        "and its maker used the experience to adjust the thickness "
        "of the next one. The lesson combined careful handwork "
        "with observation. Students learned that material, pressure, "
        "and time all influence the finished object.",
        "Education",
    ),
    PracticePassage(
        "The School Newspaper",
        "The student newspaper planned an article about the new "
        "bike racks beside the gym. Reporters interviewed the "
        "caretaker, a student who cycled each day, and the staff "
        "member responsible for the budget. The editor asked them "
        "to verify the installation date and distinguish confirmed "
        "facts from predictions about future use. A photograph "
        "showed the racks from the entrance so readers could see "
        "where they were located. Before publication, the people "
        "quoted checked their words for accuracy but did not "
        "approve the whole story. Reporting helped the class "
        "understand how a public decision affected different "
        "members of the school community. "
        "The editor corrected a date after checking the meeting minutes.",
        "Education",
    ),
    PracticePassage(
        "The Water Cycle Model",
        "The class placed a shallow dish of water inside a clear "
        "covered container and set it near a sunny window. After "
        "several hours, small drops appeared on the underside "
        "of the cover. Students drew the movement of water from "
        "the dish to the surface and back again. The model showed "
        "evaporation and condensation, but it did not reproduce "
        "clouds or wind. The teacher asked what additional "
        "conditions would be needed to represent rainfall outdoors. "
        "By listing what the model included and left out, students "
        "learned how a simple demonstration could explain one "
        "part of a larger system. They recorded their observations "
        "before discussing the result.",
        "Education",
    ),
    PracticePassage(
        "A Math Mistake",
        "During a lesson on fractions, Theo reached the correct "
        "answer for the wrong reason. His teacher asked him to "
        "show each step on the board rather than erase the work. "
        "The class noticed that he had added the denominators "
        "as well as the numerators. They used a drawing of equal "
        "sized pieces to explain why the denominator stayed "
        "the same when the fractions had matching parts. Theo "
        "corrected the calculation and tried a second example. "
        "The mistake became useful because everyone could see "
        "where the reasoning changed direction. Learning often "
        "improves when errors are examined calmly instead of "
        "hidden. "
        "Theo explained the revised method to a classmate who had made the same error.",
        "Education",
    ),
    PracticePassage(
        "The Classroom Archive",
        "At the end of each term, the teacher asked students "
        "to choose one piece of work for a classroom archive. "
        "They added a date and a short note explaining what "
        "they had learned or would change next time. The folder "
        "included early drawings, revised reports, and a group "
        "map of the school garden. When a new class arrived, "
        "they browsed the collection and saw how projects had "
        "developed over several years. The archive was not a "
        "display of perfect answers; it preserved the process "
        "behind them. Looking back helped students recognize "
        "progress that can be difficult to notice from one "
        "assignment to the next.",
        "Education",
    ),
    PracticePassage(
        "The Art Critique",
        "During a gallery walk, students looked at each other's "
        "paintings before hearing how they were made. They "
        "described colors, shapes, and areas that drew their "
        "attention, then asked the artist about one deliberate "
        "choice. The teacher encouraged comments about the work "
        "rather than judgments about the person who made it. "
        "A student explained that a pale strip across the canvas "
        "represented morning light, not an unfinished section. "
        "The conversation helped classmates see different "
        "interpretations without searching for one correct "
        "answer. A thoughtful critique gives an artist useful "
        "information and teaches the audience to look more "
        "carefully. "
        "Several students later revised their descriptions after hearing the artist's explanation.",
        "Education",
    ),
    PracticePassage(
        "A Student's Presentation",
        "Leila prepared a short presentation about the history "
        "of the town's ferry. She chose three photographs, "
        "checked their dates, and practiced explaining why "
        "the route had changed. The first rehearsal ran too "
        "long, so she removed two details that did not support "
        "her main point. During the presentation, a classmate "
        "asked how winter weather affected the schedule. Leila "
        "did not know the exact answer, but she described the "
        "source she would consult. Her teacher praised the "
        "honest response and the clear use of evidence. Preparing "
        "to speak helped her organize the material for listeners "
        "who were meeting the topic for the first time.",
        "Education",
    ),
    PracticePassage(
        "The Lab Safety Briefing",
        "Before the chemistry activity, the instructor reviewed "
        "where students could find eye protection, a spill kit, "
        "and the room's emergency exit. Each pair read the "
        "procedure and identified which steps required adult "
        "supervision. One student asked whether a glass beaker "
        "could be carried while hot; the teacher demonstrated "
        "the heat-resistant holder and explained why hands "
        "should stay clear. Students repeated the key instructions "
        "in their own words before beginning. Safety information "
        "is easier to remember when learners understand the "
        "reason behind it. The briefing took only a few minutes "
        "and allowed the rest of the lesson to proceed with "
        "confidence.",
        "Education",
    ),
    PracticePassage(
        "A Story Circle",
        "The language class arranged its chairs in a circle "
        "and invited each student to tell a short story about "
        "a place they knew well. One person described a crowded "
        "harbor, another remembered a quiet courtyard after "
        "rain. Listeners noted unfamiliar words and asked "
        "questions after each speaker had finished. The teacher "
        "wrote useful phrases on the board without interrupting "
        "the stories to correct every small error. At the end, "
        "students chose one sentence to revise for clarity. "
        "The activity gave everyone a reason to speak and "
        "a chance to learn from the group's different experiences. "
        "Listening was as important as telling.",
        "Education",
    ),
    PracticePassage(
        "The Volunteer Tutor",
        "A volunteer tutor met with Arjun twice a week to "
        "practice reading instructions and summarizing short "
        "articles. They began with topics he already enjoyed, "
        "then gradually included unfamiliar material. When "
        "a paragraph was difficult, the tutor asked him to "
        "identify the sentence that carried the main idea. "
        "They kept a record of new words and reviewed them "
        "at the start of the next session. The tutor did not "
        "rush through a list of exercises; they chose a pace "
        "that left room for questions. Regular encouragement "
        "helped Arjun become more willing to try a challenging "
        "page on his own. "
        "They celebrated progress by choosing a new article for their next meeting.",
        "Education",
    ),
    PracticePassage(
        "The Model Ecosystem",
        "Students built a model pond from a shallow tray, "
        "stones, water plants, and paper animal labels. They "
        "placed the organisms where each might find food "
        "or shelter, then traced how energy moved through "
        "the system. When they removed the insect labels, "
        "they saw that several fish and birds lost a food "
        "source. The model simplified a living ecosystem "
        "and could not represent seasonal change or migration. "
        "Still, it helped the class ask what might happen "
        "if one part of a habitat disappeared. Students "
        "wrote down their predictions before discussing "
        "the connections they had noticed. "
        "A follow-up lesson compared their model with observations from a real wetland.",
        "Education",
    ),
    PracticePassage(
        "Measuring Shadows",
        "The science class placed a meter stick upright in "
        "the playground and measured its shadow at three "
        "times during the day. They marked the end with "
        "chalk and recorded the time beside each length. "
        "At noon, the shadow was shorter than it had been "
        "in the morning, then stretched across the pavement "
        "again in the afternoon. A cloud briefly softened "
        "the edge, so the group repeated that measurement "
        "when the light returned. The activity connected "
        "the Sun's apparent position with changing shadows. "
        "Careful notes helped students compare results "
        "instead of relying on memory. "
        "They repeated the observations the following week to see whether the pattern held.",
        "Education",
    ),
    PracticePassage(
        "The Reading Challenge",
        "The school reading challenge asked students to explore "
        "books from different places and time periods. Each "
        "reader chose a personal goal, such as trying a new "
        "genre or finishing a longer novel. A small card "
        "recorded titles and one thought about each book, "
        "not just the number of pages completed. The librarian "
        "set aside time for students to recommend stories "
        "to one another. Some discovered that a book they "
        "had selected reluctantly became a favorite; others "
        "learned which topics they preferred. The challenge "
        "celebrated curiosity rather than speed and made "
        "the library feel like a place where every kind "
        "of reader could begin.",
        "Education",
    ),
    PracticePassage(
        "The Debate Notes",
        "During a civics lesson, students took notes on a "
        "discussion about how the town should use an empty "
        "lot. They recorded each proposal, the evidence "
        "offered, and questions that had not been answered. "
        "One group favored a garden, while another described "
        "the need for a sheltered bus stop. The note taker "
        "avoided labeling either idea as foolish or obvious. "
        "After the debate, the class reviewed the notes and "
        "found that both proposals addressed different "
        "community needs. Clear notes helped them continue "
        "the conversation in a later lesson without relying "
        "on anyone's memory of who spoke first. "
        "The record gave quieter students a chance to revisit their ideas.",
        "Education",
    ),
    PracticePassage(
        "The School Orchestra",
        "The school orchestra rehearsed a new piece in sections "
        "before playing it from beginning to end. The strings "
        "worked on a quiet passage, listening for a shared "
        "bowing direction, while the brass practiced a short "
        "entrance that needed to be precise. The conductor "
        "marked two measures for extra attention and explained "
        "how they connected to the following phrase. Students "
        "wrote the rehearsal note in their music folders "
        "so they could practice at home. No single instrument "
        "carried the whole melody. The piece became clearer "
        "when players listened across the group and adjusted "
        "their timing together. "
        "They marked the difficult brass entrance to rehearse it slowly at the next practice.",
        "Education",
    ),
    PracticePassage(
        "Understanding a Graph",
        "The class compared two graphs showing monthly rainfall "
        "in different regions. One chart began its vertical "
        "scale above zero, making a modest difference look "
        "much larger than it was. Students checked the labels, "
        "units, and date range before describing the pattern. "
        "They then redrew the data with a full scale and "
        "discussed which view answered their question more "
        "clearly. A graph can reveal a trend quickly, but "
        "its design affects what readers notice. Learning "
        "to inspect axes and sources helps students make "
        "careful comparisons instead of repeating the first "
        "impression a chart creates. "
        "Students explained which scale best represented the difference they were studying.",
        "Education",
    ),
    PracticePassage(
        "The Museum Worksheet",
        "Before visiting the transport museum, students received "
        "a worksheet with questions about design rather than "
        "a list of dates to copy. They were asked to compare "
        "the seats in two train carriages and consider how "
        "each layout served its passengers. A sketch box "
        "encouraged them to record a detail they might forget. "
        "At the museum, a guide explained why one carriage "
        "had wider doors for luggage and another had a "
        "separate space for parcels. The worksheet left "
        "room for new questions that came up during the visit. "
        "Structured observation helped students look closely "
        "without turning the museum into a race to finish.",
        "Education",
    ),
    PracticePassage(
        "A Clear Experiment",
        "The class wanted to find out whether paper towels "
        "absorbed different amounts of water. Each team "
        "used the same size sheet and poured water from "
        "a marked cup at a steady rate. They changed only "
        "the brand between trials and recorded when drops "
        "began to fall through. One group folded its towel "
        "twice, so its result could not be compared fairly "
        "with the others. They repeated the test using the "
        "same method and explained why consistency mattered. "
        "A clear experiment makes it easier to understand "
        "what caused a result. The class also noted that "
        "their small sample could not represent every towel.",
        "Education",
    ),
    PracticePassage(
        "The Peer Review",
        "In the science course, students reviewed each other's "
        "project plans before ordering materials. A reviewer "
        "checked whether the question could be tested, whether "
        "the measurements were clear, and whether the schedule "
        "allowed time to repeat a trial. One plan needed "
        "a safer way to handle warm water, while another "
        "lacked a method for recording results. Authors "
        "considered the comments and noted which changes "
        "they accepted. Peer review improved the plans before "
        "the work began, when adjustments were still easy. "
        "It also taught students to give feedback that was "
        "specific, respectful, and connected to the goal. "
        "Authors could ask reviewers to clarify a suggestion before revising.",
        "Education",
    ),
    PracticePassage(
        "The Geography Project",
        "For a geography project, each group studied how "
        "people traveled between the town centre and the "
        "new hospital. They compared bus routes, walking "
        "paths, and road connections using a map with a "
        "consistent scale. A student who used a wheelchair "
        "pointed out that a short route included a steep "
        "curb without a ramp. The class added accessibility "
        "notes rather than relying only on distance. Their "
        "final display showed several routes and described "
        "who might find each one useful. Geography involves "
        "places and patterns, but it also asks how people "
        "experience those places differently. "
        "The class recommended checking the route with residents before publishing its map.",
        "Education",
    ),
    PracticePassage(
        "The Vocabulary Notebook",
        "When Mei encountered an unfamiliar word while reading, "
        "she wrote the full sentence in her vocabulary "
        "notebook instead of copying a dictionary definition "
        "alone. She guessed the meaning from context, checked "
        "a reliable reference, and added a new example of "
        "her own. The notebook included words from science, "
        "stories, and conversations with classmates. Once "
        "a week, Mei reviewed a few entries and tried using "
        "them in a paragraph. Some words became familiar "
        "quickly; others needed several encounters. A useful "
        "record connects meaning with context and practice, "
        "helping new language become part of a student's "
        "active vocabulary. "
        "Mei added pronunciation notes when a new word was difficult to say.",
        "Education",
    ),
    PracticePassage(
        "An Interview with a Historian",
        "The students prepared questions for a historian who "
        "was studying the town's old canal. They read a short "
        "article first and marked details they wanted to "
        "understand better. During the visit, the historian "
        "described how maps and shipping records helped "
        "reconstruct the route. One student asked whether "
        "the records agreed, and learned that some dates "
        "were uncertain. The class wrote notes and asked "
        "permission before recording a short audio excerpt. "
        "Afterward, they compared the interview with the "
        "printed sources. Listening to an expert added "
        "perspective, while checking the evidence helped "
        "students avoid treating one account as complete. "
        "They cited the archive records beside the details that remained uncertain.",
        "Education",
    ),
    PracticePassage(
        "The Campus Workshop",
        "At the college workshop, new students learned how "
        "to use hand tools before beginning their design "
        "projects. The instructor showed how to secure a "
        "piece of wood, choose the correct saw, and keep "
        "fingers clear of the cutting line. Each student "
        "practiced on scrap material and returned tools "
        "to labeled storage when finished. One bench had "
        "a loose clamp, so the group tagged it for repair "
        "rather than continuing with an unstable setup. "
        "The workshop taught practical skills alongside "
        "care for shared equipment. Students could work "
        "independently once they demonstrated the safe "
        "procedure. "
        "The instructor checked each student's grip before the next practice task began.",
        "Education",
    ),
    PracticePassage(
        "The Course Syllabus",
        "At the first class meeting, the instructor walked "
        "through the syllabus and explained how each assignment "
        "supported the course goals. The schedule listed "
        "reading dates, project milestones, and the weeks "
        "when students could ask for draft feedback. A note "
        "described how to request an extension if illness "
        "or another serious problem disrupted the plan. "
        "Students asked whether group work would be graded "
        "as a team or individually, and the instructor "
        "clarified the criteria. A syllabus is more than "
        "a calendar; it sets expectations and gives learners "
        "a reference point when the term becomes busy. "
        "Clear expectations support fair teaching. "
        "Students kept the syllabus nearby when planning the first project milestone.",
        "Education",
    ),
    PracticePassage(
        "The Science Poster",
        "The science club prepared a poster about its observations "
        "of a nearby pond. The students chose one clear question, "
        "summarized their method, and displayed the results "
        "in a graph with labeled axes. They included a photograph "
        "of the sampling location but avoided showing visitors "
        "without permission. During a practice presentation, "
        "a teacher asked how many visits supported the conclusion. "
        "The club added that limitation beside the chart "
        "rather than hiding it in small print. A poster must "
        "be readable from a short distance and honest about "
        "what the evidence can show. Design helped the audience "
        "follow the investigation. "
        "The club practiced answering questions without claiming more than its observations showed.",
        "Education",
    ),
    PracticePassage(
        "Writing a Bibliography",
        "Before submitting her research report, Elena checked "
        "the bibliography against the sources she had actually "
        "used. One web page had changed its title, and a "
        "printed book needed a publication year. She followed "
        "the citation style provided by her teacher and made "
        "sure each entry included enough detail for a reader "
        "to find the source. When she could not confirm one "
        "date, she asked the librarian rather than guessing. "
        "A bibliography gives credit to other writers and "
        "allows readers to examine the evidence themselves. "
        "Careful citations make research more transparent "
        "and help students distinguish their own conclusions "
        "from borrowed ideas.",
        "Education",
    ),
    PracticePassage(
        "The Graduation Speech",
        "The student speaker began drafting her graduation "
        "speech by listing moments that classmates would "
        "recognize: the first day in a new building, a science "
        "fair interrupted by rain, and a concert that required "
        "three rehearsals. She chose a few examples rather "
        "than trying to summarize every year. Her teacher "
        "helped shorten long sentences and checked that "
        "the humor would feel welcoming to families in "
        "the audience. During rehearsal, she paused after "
        "the final line instead of rushing off the stage. "
        "A good speech honors a shared experience while "
        "leaving room for many different futures. The "
        "students listened closely because the words felt "
        "specific to their class.",
        "Education",
    ),
)


PASSAGES = (
    PASSAGES
    + _GENERAL_PASSAGES
    + _TECHNOLOGY_PASSAGES
    + _BUSINESS_PASSAGES
    + _EDUCATION_PASSAGES
)


def get_passages_by_category(category: str) -> tuple[PracticePassage, ...]:
    """Return passages assigned to the requested category."""
    return tuple(passage for passage in PASSAGES if passage.category == category)


__all__ = [
    "PASSAGES",
    "PASSAGE_CATEGORIES",
    "PracticePassage",
    "get_passages_by_category",
]
