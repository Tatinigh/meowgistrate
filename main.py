import streamlit as st
import time
import random
TRIGGERS = {
    "confused": [
        "idk", "idc", "idk tbh", "idk anymore", "maybe", "i guess", "not sure",
        "unsure", "whatever", "kinda", "sort of", "something like", "vibes??",
        "???", "huh", "what is happening", "wait what", "help", "brain empty",
        "buffering", "loading", "loading...", "i’m lost", "im lost","loading"
        "i don't get it", "make it make sense","wait what","help","brain empty","buffering","no thoughts head empty","processing","this makes no sense","i don’t get it","this makes no sense", "am i missing something"
    ],

    "crying": [
        "i feel sad", "i’m tired", "im tired", "i’m exhausted", "im exhausted",
        "i’m burnt out", "im burnt out", "i can’t do this", "i cant do this",
        "i’m done", "im done", "i feel lost", "i hate myself",
        "why am i like this", "this hurts", "everything is falling apart",
        "i’m not okay", "im not okay", "i need a break", "life is hard",
        "mentally drained", "emotionally exhausted",
        "crying screaming throwing up", "sobbing", "spiraling",
        "having a breakdown", "i’m unwell", "im unwell","i hate myself","crying screaming throwing up", "sobbing", "spiraling",
        "having a breakdown", "i’m unwell", "im unwell",
        "i’m not built for this", "im not built for this",
        "can’t catch a break", "cant catch a break",
        "i’m overwhelmed", "im overwhelmed",
        "😭", "😔", "💔", "🥲"
    ],

    "devastated": [
        "i copied", "chatgpt did this", "last minute", "no prep", "winging it",
        "didn’t study", "didnt study", "didn’t read", "didnt read",
        "didn’t attend", "didnt attend", "forgot the deadline",
        "no sleep", "3am energy", "hope this works",
        "this will definitely work", "trust the process",
        "rawdogging life", "speedrunning failure", "this is fine",
        "absolute disaster", "cooked", "i’m finished", "im finished",
        "it’s over", "its over", "!!!","submitted without checking",
        "no sleep", "zero sleep","its over", "i’m done for", "im done for",
        "this ruined me", "why did i do this",
        "!!!", "!!!!!"
    ],

    "questionable": [
        "technically legal", "what’s the worst that can happen",
        "whats the worst that can happen", "should i lie", "should i ghost",
        "should i text my ex", "should i stalk", "i think it’s fine",
        "i think its fine", "probably fine", "low risk", "everyone does it",
        "just this once", "not that deep", "harmless", "for the plot",
        "curiosity won", "morally grey", "red flag but",
        "questionable at best", "hear me out", "don’t judge me",
        "dont judge me", "am i wrong for this","is this bad",
        "no one will know", "it’ll be fine",
        "i can explain","situationship","no texts","no calls" ,"i think it’s fine", "i think its fine",
        "probably fine", "low risk", "everyone does it",
        "just this once"   ],

    "funny": [
        "lol", "lmao", "haha", "crying laughing", "screaming",
        "this is sending me", "i’m dead", "im dead", "i’m weak", "im weak",
        "not me doing this", "failed successfully", "help 😭",
        "unhinged", "unironically funny", "accidental comedy",
        "jokes aside", "satire", "joking obviously",
        "clown behavior", "main character moment", "💀", "😂", "not me doing this", "why am i like this 😭",
        "failed successfully", "help 😭",
        "unhinged", "feral",
        "unironically funny", "accidental comedy",
        "this is wild", "this is crazy",
        "jokes aside", "satire", "joking obviously",
        "clown behavior", "self roast",
        "main character moment", "comedic timing"
    ],

    "diva": [
        "i’m the best", "im the best", "obviously", "of course i can",
        "effortless", "natural at this", "born for this", "built different",
        "main character", "it’s giving", "its giving", "slay", "serve",
        "period", "as i should", "trust me", "they’re just jealous",
        "i always win", "watch me", "light work", "easy for me",
        "stay mad", "i know my worth", "queen behavior", "icon behavior","m the best", "obviously",
        "of course i can", "of course",
        "effortless", "light work", "easy",
        "natural at this", "born for this",
        "built different", "main character",
        "it’s giving", "its giving",
        "slay", "serve", "ate",
        "period", "as i should",
        "trust me", "watch this",
        "they’re just jealous",
        "i always win", "i never lose",
        "stay mad", "say less",
        "i know my worth", "queen behavior",
        "icon behavior", "legend behavior",
        "this is my era", "this is my moment","i want to be better"
    ],
}
PRIORITY_ORDER = [
    "devastated",
    "questionable",
    "diva",
    "funny",
    "crying",
    "confused"
]
RESPONSES = {

    "confused": [
        "I’m trying to follow, but the trail just disappears.",
        "This feels like half a thought that escaped early.",
        "I’m missing several chapters here.",
        "You started somewhere and ended… elsewhere.",
        "This feels abstract in a way I didn’t consent to.",
        "I have questions and zero answers.",
        "I don’t know what you want, but it’s something.",
        "This reads like a draft that never became a plan.",
        "I’m confused and I literally process information for a living.",
        "There are words here, but the meaning is hiding.",
        "This feels intentionally vague. Or accidentally.",
        "I fear the context has left the chat.",
        "I’m squinting and it’s not helping.",
        "This is conceptually unclear.",
        "You lost me very early on.",
        "This feels like vibes with no structure.",
        "I’m not sure what outcome you’re expecting.",
        "This feels unfinished. Mentally.",
        "I can’t tell if this is a question or a statement.",
        "Something is missing and it’s important.",
        "I’m waiting for the point.",
        "This feels like a thought bubble, not a sentence.",
        "I need more information. A lot more.",
        "I understand the words individually.",
        "The idea hasn’t fully loaded.",
        "I think you meant something else.",
        "This feels like confusion in text form.",
        "I want to help but I don’t know where to start.",
        "This is unclear in a very committed way.",
        "I’m reading it again. Still nothing.",
        "You might know what you mean. I do not.",
        "This feels like an inside thought.",
        "I need clarification before judgment.",
        "I’m genuinely lost.",
        "This is vague on purpose, isn’t it?",
        "I feel like I joined late.",
        "This is missing intent.",
        "The logic is currently invisible.",
        "This could mean several things. None are clear.",
        "I fear we skipped a step.",
        "This reads like confusion, not inquiry.",
        "I’m struggling to place this.",
        "This is context-free content.",
        "I don’t know what to evaluate here.",
        "This is not enough to work with.",
        "You might need to explain again.",
        "This feels unfinished in every way.",
        "I’m confused but respectfully.",
        "This lacks direction.",
        "I need a clearer signal."
    ],

    "crying": [
        "This sounds heavy.",
        "You seem genuinely overwhelmed.",
        "This feels exhausting in a quiet way.",
        "You sound like you’re running on empty.",
        "This reads like burnout talking.",
        "I’m not judging, I’m concerned.",
        "This feels emotionally draining.",
        "You seem really tired, not lazy.",
        "This is more than just a bad day.",
        "You sound like you need rest, not advice.",
        "This feels like you’re carrying too much.",
        "I hear frustration and sadness here.",
        "This reads like someone at their limit.",
        "I won’t joke about this one.",
        "You sound stretched thin.",
        "This feels like accumulated exhaustion.",
        "This isn’t weakness, it’s overload.",
        "You seem emotionally worn down.",
        "This feels like a breaking point.",
        "You sound discouraged.",
        "This is a lot for one person.",
        "You don’t sound okay, and that matters.",
        "This reads like quiet distress.",
        "You seem deeply drained.",
        "This feels like a cry for relief.",
        "You sound burnt out in a real way.",
        "This feels heavy and unresolved.",
        "I wish I had an easy fix here.",
        "You sound tired of trying.",
        "This feels overwhelming.",
        "You’re clearly struggling.",
        "This reads like emotional fatigue.",
        "This is more sad than funny.",
        "You seem worn down.",
        "This feels like accumulated stress.",
        "You sound like you need support.",
        "This isn’t something to brush off.",
        "You seem mentally exhausted.",
        "This feels like emotional overload.",
        "You sound discouraged and tired.",
        "This reads like quiet despair.",
        "This feels like too much at once.",
        "You sound overwhelmed, honestly.",
        "This is heavy.",
        "This feels like burnout.",
        "You deserve a pause.",
        "This sounds genuinely hard.",
        "I’m not laughing here.",
        "This feels painful.",
        "You’re clearly not okay right now."
    ],

    "devastated": [
        "This is not going well.",
        "I am deeply alarmed.",
        "This plan is actively collapsing.",
        "Nothing about this feels safe.",
        "This is chaos with confidence.",
        "I need you to rethink everything.",
        "This is not a strategy.",
        "This is what panic looks like.",
        "This feels irreversibly bad.",
        "I’m stressed just reading this.",
        "This is a disaster in progress.",
        "This choice is doing you no favors.",
        "This is concerning on multiple levels.",
        "This plan has already failed.",
        "This is not recoverable energy.",
        "This feels like a future regret.",
        "This is reckless optimism.",
        "I do not see this ending well.",
        "This is deeply unserious.",
        "This is an avoidable problem.",
        "This is alarming confidence.",
        "This is self-sabotage coded.",
        "This feels catastrophically wrong.",
        "This is not how this should be done.",
        "This reads like desperation.",
        "This is panic disguised as a plan.",
        "This is a bad decision stack.",
        "This is a lesson loading.",
        "This is not fine.",
        "This is deeply flawed.",
        "This is an emotional emergency.",
        "This is concerning behavior.",
        "This is not a good idea.",
        "This is wildly irresponsible.",
        "This feels doomed.",
        "This is chaos energy.",
        "This is setting yourself up.",
        "This feels irreversible.",
        "This is not how success works.",
        "This is avoidable pain.",
        "This is extremely worrying.",
        "This is a hard no.",
        "This is a disaster waiting.",
        "This is confidence without preparation.",
        "This is concerning logic.",
        "This is not the move.",
        "This is a poor decision.",
        "This is genuinely bad.",
        "This is not acceptable.",
        "This is self-destructive."
    ],

    "questionable": [
        "This feels like a bad idea.",
        "I’m not convinced this is smart.",
        "This raises concerns.",
        "This feels morally shaky.",
        "I would reconsider.",
        "This logic is fragile.",
        "This feels risky.",
        "This is side-eye worthy.",
        "This is not reassuring.",
        "This feels poorly justified.",
        "I don’t trust this plan.",
        "This is suspicious reasoning.",
        "This feels impulsive.",
        "This could backfire.",
        "This feels unnecessary.",
        "I would not recommend this.",
        "This is walking a thin line.",
        "This feels like future regret.",
        "This explanation is weak.",
        "This is not well thought out.",
        "This is uncomfortable logic.",
        "This feels ethically questionable.",
        "This makes me uneasy.",
        "This is not convincing.",
        "This feels like rationalization.",
        "This is risky behavior.",
        "This logic is concerning.",
        "This seems avoidable.",
        "This is not reassuring at all.",
        "This feels like denial.",
        "This is a gamble.",
        "This is suspicious confidence.",
        "This doesn’t sit right.",
        "This feels misguided.",
        "This is a yellow flag.",
        "This is poorly reasoned.",
        "This feels careless.",
        "This seems unnecessary risky.",
        "This raises eyebrows.",
        "This logic is questionable.",
        "This could go badly.",
        "This feels ill-advised.",
        "This doesn’t inspire confidence.",
        "This is not a strong argument.",
        "This feels off.",
        "This is concerning justification.",
        "This is not ideal.",
        "This is risky logic.",
        "This feels wrong.",
        "This is a questionable call."
    ],

    "funny": [
        "Okay that was actually funny.",
        "I laughed, unfortunately.",
        "This worked better than expected.",
        "That was unintentionally hilarious.",
        "I respect the chaos.",
        "This is funny in a bad way.",
        "That joke landed.",
        "This is absurd but amusing.",
        "I didn’t expect that.",
        "This is lowkey hilarious.",
        "That was clever.",
        "I hate that this is funny.",
        "This is entertaining nonsense.",
        "You got me with that.",
        "That was chaotic but funny.",
        "This made me pause.",
        "That’s a solid joke.",
        "This is accidentally comedic.",
        "I see the humor.",
        "That actually worked.",
        "This is funny against my will.",
        "This is dumb but amusing.",
        "That was well timed.",
        "This is humorous chaos.",
        "I respect the delivery.",
        "That was clever phrasing.",
        "This is unserious but funny.",
        "I’m entertained.",
        "That was unexpected.",
        "This is silly in a good way.",
        "That was a good bit.",
        "This is comedy adjacent.",
        "I laughed a little.",
        "That was playful.",
        "This has comedic value.",
        "That worked somehow.",
        "This is amusing nonsense.",
        "That was funny timing.",
        "This is lighthearted chaos.",
        "That was clever.",
        "This is funny logic.",
        "That joke hit.",
        "This is silly fun.",
        "That made me smile.",
        "This is enjoyable chaos.",
        "That landed better than expected.",
        "This is entertaining.",
        "That was funny.",
        "This is comedic."
    ],

    "diva": [
        "The confidence is impressive.",
        "You sound extremely sure of yourself.",
        "This is bold energy.",
        "That’s a lot of confidence.",
        "You clearly believe in yourself.",
        "This is main character behavior.",
        "You’re selling this hard.",
        "This confidence is loud.",
        "You seem very certain.",
        "This is confident to a fault.",
        "You’re not doubting yourself at all.",
        "That’s bold.",
        "You sound convinced.",
        "This is confident delivery.",
        "You really trust yourself.",
        "This is strong self-belief.",
        "You sound assured.",
        "This is confident energy.",
        "You’re backing yourself fully.",
        "That’s unwavering confidence.",
        "You’re very sure.",
        "This is confident framing.",
        "You sound convinced of success.",
        "That’s fearless confidence.",
        "You’re fully committed.",
        "This is bold confidence.",
        "You sound self-assured.",
        "That’s unapologetic confidence.",
        "You’re owning it.",
        "This is assertive energy.",
        "You sound unbothered.",
        "This is confident posture.",
        "You believe in this deeply.",
        "This is high confidence.",
        "You’re standing by this.",
        "This is confident messaging.",
        "You sound unwavering.",
        "This is bold self-belief.",
        "You’re not hesitating.",
        "This is confident tone.",
        "You sound certain.",
        "This is strong confidence.",
        "You’re fully confident.",
        "This is assertive confidence.",
        "You sound very sure.",
        "This is confident energy.",
        "You’re backing this hard.",
        "This is diva behavior.",
        "You are not doubting yourself."
    ]
}
VERDICT_GFS={
    "confused":r"C:\Users\TATINI\OneDrive\Desktop\code\python\meowgistrate\confused-removebg-preview.png",
    "crying":r"C:\Users\TATINI\OneDrive\Desktop\code\python\meowgistrate\crying-removebg-preview.png",
    "devastated":r"C:\Users\TATINI\OneDrive\Desktop\code\python\meowgistrate\devastated-removebg-preview.png",
    "questionable":r"C:\Users\TATINI\OneDrive\Desktop\code\python\meowgistrate\sideye-removebg-preview.png",
    "funny":r"C:\Users\TATINI\OneDrive\Desktop\code\python\meowgistrate\mwehe-removebg-preview.png",
    "diva":r"C:\Users\TATINI\OneDrive\Desktop\code\python\meowgistrate\what_a_diva-removebg-preview.png"
}
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Covered+By+Your+Grace&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Covered+By+Your+Grace&family=Over+the+Rainbow&display=swap');
.cat{
    display: flex;
    flex-direction: column;
    align-items: center;
    margin-top: 40px;      
    }
.cat-pic{
    display:flex;
    align-items:center
    gap:16px;
}           
.cat-title{
    font-family: "Covered By Your Grace", cursive!important;
    font-weight: 400;
    font-style: bold!important;
    color:#F99256!important;
    text-align:center;
    margin-top:0px;
    margin-bottom:0px!important;
    font-size:4rem!important;
    }
.cat-img{
    width:90px;
    margin-top:9px;
}
.cat-subtitle{
    font-family: "Over the Rainbow", cursive!important;
    font-size:1.5rem!important;
    text-align:center;
    margin-top:0!important;
    font-color:#FFFFFF!important
    }
.verdict_text{
    font-family: "Over the Rainbow", cursive!important;
    font-size:2rem!important;
    text-align:center;
    margin-top:0!important;
    font-color:#FFFFFF!important         }
</style>""",unsafe_allow_html=True)
col1,col2,col3,col4=st.columns([1,4,1,1])
with col1:
    st.write("   ")
with col2:
    st.markdown("<div class='cat-title'>MEOWGISTRATE</div>",unsafe_allow_html=True)
with col3:
   st.image("C:/Users/TATINI/OneDrive/Desktop/code/python/meowgistrate/lol.gif",width=120)
with col4:
    st.write("   ")
col1,col2,col3,col4=st.columns([1,4,1,1])
with col1:
    st.write("   ")
with col2:
    st.markdown("<div class='cat-subtitle'>judgement day</div>", unsafe_allow_html=True)
with col3:
    st.write("   ")
with col4:
    st.write("   ")   
reaction_slot=st.empty()
reaction_slot.markdown("<div style='height:200px'></div>",unsafe_allow_html=True)
st.markdown("<div style='height:40px'</div>",unsafe_allow_html=True)
input=st.text_area("",placeholder="sup",height=80)
judge=st.button("judge me 😼")
def get_verdict(text):
    text=text.lower()
    for i in PRIORITY_ORDER:
        for j in TRIGGERS:
            if j in text:
                return i
    return "confused"
def get_response(verdict):
    return  random.choice(RESPONSES[verdict])

if judge and input.strip():
    with reaction_slot.container():
        st.image(r"C:\Users\TATINI\OneDrive\Desktop\code\python\meowgistrate\idle-removebg-preview.png",width=140)
    time.sleep(2)
    verdict=get_verdict(input)
    reply=get_response(verdict)

    gif=VERDICT_GFS.get(verdict,"")
    with reaction_slot.container():
        st.image(gif,width=140)
        st.markdown(reply)