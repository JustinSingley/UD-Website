"""Explore UD: a beginner-friendly University of Delaware guide built with Drafter.

Student project. Cost entries are user-provided estimates, not official UD rates.
The activity list is an example; it is not an official list of UD organizations.
"""

from dataclasses import dataclass
from drafter import *


# Drafter's site configuration functions are explained in its documentation.
# Replace the author below with your actual name before submitting.
set_website_title("Explore UD")
set_site_information(
    author="Justin Singley",
    description="Explore UD: costs, campus life, and activities for future students.",
    sources="University of Delaware official website: https://www.udel.edu/;, ChatGPT LLM",
    planning="Copy of CS1 Final project 0_Pick a Problem.docx, CS1 Final Project 1_Design.docx, Website Flowchart.pdf",
    links=["https://www.udel.edu/"]
)
set_website_framed(False)
# The About This Website button uses our own "about" route.
# Drafter also provides a separate built-in "--about" route.
# Uncomment for the final deployed version after finishing all debugging:
# hide_debug_information()


@dataclass
class Interest:
    """An example activity a visitor can choose to save."""
    name: str
    category: str
    saved: bool


@dataclass
class State:
    """Store values that should remain available across website pages."""
    student_name: str
    residency: str
    estimated_cost: float
    interests: list[Interest]
    feedback_message: str


def make_starting_state() -> State:
    """Create a new visitor with six example activities to choose from."""
    return State(
        student_name="",
        residency="In-State",
        estimated_cost=0.0,
        interests=[
            Interest("Club Sports", "Sports", False),
            Interest("Student Government", "Leadership", False),
            Interest("Engineering Clubs", "Academics", False),
            Interest("Community Service", "Volunteering", False),
            Interest("Music and Arts", "Arts", False),
            Interest("Outdoor Activities", "Recreation", False)
        ],
        feedback_message=""
    )


def navigation(current_page: str) -> list:
    """Provide navigation links and gray out the current page."""
    pages = [
        ("Home", "index"),
        ("View Tuition", "cost"),
        ("Explore Housing", "housing"),
        ("Discover Student Life", "student_life"),
        ("Browse Activities", "activities"),
        ("View Favorites", "saved_interests"),
        ("Leave Feedback", "feedback"),
        ("About This Website", "about")
    ]
    buttons = [HorizontalRule()]
    for label, destination in pages:
        if destination == current_page:
            buttons.append(change_background_color(
                Button(label, destination), "gray"))
        else:
            buttons.append(Button(label, destination))
    return buttons



@route
def about(state: State) -> Page:
    """Show the project information and planning document names."""
    return Page(state, [
        Header("About Explore UD"),
        Header("Description", 2),
        "Explore UD: costs, campus life, and activities for future students.",
        Header("Sources", 2),
        "University of Delaware official website and ChatGPT LLM.",
        Link("University of Delaware Official Website", "https://www.udel.edu/"),
        Header("Planning", 2),
        "Copy of CS1 Final project 0_Pick a Problem.docx",
        "CS1 Final Project 1_Design.docx",
        "Website Flowchart.pdf",
        "These planning files are uploaded in the GitHub repository.",
        Link("View Project Repository", "https://github.com/JustinSingley/UD-Website")
    ] + navigation("about"))


@route
def index(state: State) -> Page:
    """Display the welcome page and allow a visitor to enter their name."""
    greeting = "Welcome to Explore UD!"
    if state.student_name != "":
        greeting = "Welcome, " + state.student_name + "!"
    return Page(state, [
        Header("Explore UD"),
        Header(greeting, 2),
        "Learn about costs, campus living, student life, and activities at UD.",
        "What is your name?",
        TextBox("new_name", state.student_name),
        Button("Save Name", "save_name"),
        Header("Choose a page to explore", 2)
    ] + navigation("index"))


@route
def save_name(state: State, new_name: str) -> Page:
    """Save a visitor's name, then show the personalized welcome page."""
    state.student_name = new_name.strip()
    return index(state)


@route
def cost(state: State) -> Page:
    """Show an estimated cost calculator using visitor-supplied numbers."""
    contents = [
        Header("Cost of Attendance"),
        "Use your own annual estimates. These are NOT official UD prices.",
        "Where do you live?",
        SelectBox("new_residency", ["In-State", "Out-of-State"], state.residency),
        "Your estimated yearly tuition and fees ($):",
        TextBox("tuition", 0, "number"),
        "Your estimated yearly housing, meals, and other costs ($):",
        TextBox("other_costs", 0, "number"),
        Button("Calculate Cost", "calculate_cost")
    ]
    if state.estimated_cost > 0:
        contents.append("Your estimated yearly total: $" + format(state.estimated_cost, ",.2f"))
        contents.append("Residency: " + state.residency)
    contents.append("Check udel.edu for up-to-date tuition and housing prices.")
    return Page(state, contents + navigation("cost"))


@route
def calculate_cost(state: State, new_residency: str,
                   tuition: float, other_costs: float) -> Page:
    """Validate the numbers and save the resulting annual estimate."""
    if tuition < 0 or other_costs < 0:
        return Page(state, [
            Header("Please check your costs"),
            "Costs cannot be negative.",
            Button("Try Again", "cost")
        ] + navigation("cost"))
    state.residency = new_residency
    state.estimated_cost = tuition + other_costs
    return cost(state)


@route
def housing(state: State) -> Page:
    """Introduce residence halls and dining at UD."""
    return Page(state, [
        Header("Campus Living"),
        Header("Housing", 2),
        "Residence halls are one way to live near classes and meet new people.",
        Header("Dining", 2),
        "Students can explore dining halls, meal plans, and other dining options.",
        "Confirm options and policies on UD's official housing and dining pages."
    ] + navigation("housing"))


@route
def student_life(state: State) -> Page:
    """Describe student life and direct visitors to the activities page."""
    return Page(state, [
        Header("Life as a Blue Hen"),
        "There are campus traditions, sporting events, and ways to meet people.",
        Header("Campus Experience", 2),
        "Students can spend time on The Green and explore campus events.",
        Header("Sports", 2),
        "Visitors can learn about Blue Hens teams and school spirit.",
        Button("Find Activities", "activities")
    ] + navigation("student_life"))


@route
def activities(state: State) -> Page:
    """Show example activities with checkboxes for saving favorites."""
    contents = [
        Header("Get Involved"),
        "Choose activities that sound interesting, then select Save My Interests."
    ]
    for activity in state.interests:
        # RelatedCheckBox: the same field name collects all checked values.
        # Each checked activity contributes its name to selected: list[str].
        contents.append(RelatedCheckBox("selected", activity.name, activity.saved))
        contents.append(activity.name + " (" + activity.category + ")")
    contents.append(Button("Save My Interests", "save_activities"))
    return Page(state, contents + navigation("activities"))


@route
def save_activities(state: State, selected: list[str]) -> Page:
    """Update each activity's saved status from the checked boxes."""
    for activity in state.interests:
        if activity.name in selected:
            activity.saved = True
        else:
            activity.saved = False
    return saved_interests(state)


@route
def saved_interests(state: State) -> Page:
    """Loop through saved activities and show the visitor's favorites."""
    contents = [Header("My UD List"), "Activities you saved:"]
    saved_count = 0
    for activity in state.interests:
        if activity.saved:
            contents.append(activity.name + " - " + activity.category)
            saved_count = saved_count + 1
    if saved_count == 0:
        contents.append("You have not saved any activities yet.")
    contents.append(Button("Browse More Activities", "activities"))
    return Page(state, contents + navigation("saved_interests"))


@route
def feedback(state: State) -> Page:
    """Collect suggestions about what else visitors want to learn."""
    contents = [
        Header("Share Your Thoughts"),
        "What else would you like to know about UD?",
        TextArea("new_feedback", state.feedback_message),
        Button("Submit Feedback", "submit_feedback")
    ]
    if state.feedback_message != "":
        contents.append("Your saved feedback: " + state.feedback_message)
    return Page(state, contents + navigation("feedback"))


@route
def submit_feedback(state: State, new_feedback: str) -> Page:
    """Reject blank feedback or save a visitor's message in session State."""
    if new_feedback.strip() == "":
        return Page(state, [
            Header("Feedback Needed"),
            "Please write something before submitting.",
            Button("Try Again", "feedback")
        ] + navigation("feedback"))
    state.feedback_message = new_feedback.strip()
    return Page(state, [
        Header("Thanks for your feedback!"),
        "Your message is saved during this visit, not sent to UD.",
        Button("Back to Feedback", "feedback")
    ] + navigation("feedback"))


# UNIT TESTS: Drafter's tests must run before start_server().
# Every route has at least one test, and important input errors are tested too.
# These are sample states, not the data for a real website visitor.
assert_has(index(make_starting_state()), "Welcome to Explore UD!")
assert_has(about(make_starting_state()), "About Explore UD")
assert_state(save_name(make_starting_state(), "  Alex  "),
             State("Alex", "In-State", 0.0, make_starting_state().interests, ""))
assert_has(cost(make_starting_state()), "Cost of Attendance")
assert_equal(calculate_cost(make_starting_state(), "Out-of-State", 20000.0, 15000.0).state.estimated_cost,
             35000.0)
assert_equal(calculate_cost(make_starting_state(), "Out-of-State", -1.0, 500.0).state.estimated_cost,
             0.0)
assert_has(housing(make_starting_state()), "Residence halls")
assert_has(student_life(make_starting_state()), "Life as a Blue Hen")
assert_has(activities(make_starting_state()), "Club Sports")
assert_equal(save_activities(make_starting_state(), ["Club Sports"]).state.interests[0].saved, True)
assert_has(saved_interests(make_starting_state()), "You have not saved any activities yet.")
assert_has(feedback(make_starting_state()), "Share Your Thoughts")
assert_equal(submit_feedback(make_starting_state(), "  Nice website!  ").state.feedback_message,
             "Nice website!")
assert_equal(submit_feedback(make_starting_state(), "  ").state.feedback_message, "")


# Keep this call last. Drafter starts the local site when you run this file.
start_server(make_starting_state())



