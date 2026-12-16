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

def get_passages_by_category(category: str) -> tuple[PracticePassage, ...]:
    """Return passages assigned to the requested category."""
    return tuple(passage for passage in PASSAGES if passage.category == category)


__all__ = [
    "PASSAGES",
    "PASSAGE_CATEGORIES",
    "PracticePassage",
    "get_passages_by_category",
]
