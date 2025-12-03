# Game configuration
define config.main_menu = "main_menu_screen"

# Define characters
define narrator = Character("Narrator", what_italic=True)
define n = Character("Nayha")
define mc = Character("MC")
define arlo = Character("Arlo")
define leksei = Character("Leksei")
define mimi = Character("Mimi")
define bethany = Character("Bethany")
define fancy_guy = Character("Fancy Guy")

# Chivalry meter
default chivalry = 50
default good_ending_threshold = 50
default max_chivalry = 100
default min_chivalry = 0

# Default variables for choices
default bad_choice_ball = False
default bad_choice_mimi = False
default good_choice_bethany = False

# Dialogue color states
default dialogue_color_state = "normal"  # "normal", "good", "bad"

# ====== CHARACTER-IN-SCENE IMAGES (16 total) ======
# Characters appear in these scenes
image scene_intro = "DLScene1.png"                   # Opening narrator scene with characters
image scene_princess_intro = "DLScene2.png"                    # Princess introduction scene
image scene_mc_intro = "DLScene3.png" # MC introduction
image scene_loves_intro = "DLScene4.png"                   # Love interests introduction
image scene_princess_thoughts = "DLScene5.png" # Leksei thinking
image scene_mimi_interaction = "DLScene6.png"              # Mimi talking to MC
image scene_also_mimi = "DLScene7.png"                 # Another Mimi scene
image scene_confrontation = "DLScene8.png"      # Village confrontation
image scene_training = "DLScene9.png"    # Training scene
image scene_tutorial = "DLScene10.png"                       # Tutorial with Arlo
image scene_final = "DLScene11.png"                             # Final lake scene (reuse)
image scene_ending = "DLScene12.png"                        # Ending reflection
image scene_nayha_420 = "DLScene13.png"                     # Training scene alternative
image scene_hotel = "DLScene14.png"                                       # Hotel/Memory scene
image scene_document = "DLScene15.png"                            # Document scene
image scene_4pm = "DLScene16.png"                                     # 4:00 PM scene
image scene_finale = "DLsceneFinale.png"

# ====== BACKGROUND-ONLY IMAGES (for narrator) ======
image bg_narrator = "DLMainVillageDay.png"                  # General narrator background
image bg_dialogue = "DLMainVillageDay.png"                  # Dialogue background
image bg_tavern = "DLTavern.jpeg"               # Tavern background
image bg_ballroom = "DLBallroom.jpeg"                                    # Ballroom background
image bg_training = "DLTrainingGrounds.jpeg"                                    # Training background
image bg_village = "DLMainvillageNight.png"                                         # Village background
image bg_lake = "DLPortDay.png"                          # Lake background
image bg_palace = "DLMainVillageNight.png"                           # Palace background

# ====== TITLE SCREEN BACKGROUND ======
# Save your title screen image as "DLStartScreen.png" in the images folder
image title_background = "DLStartScreen.png"

# ====== DIALOGUE BOX IMAGES ======
# Create solid color images for dialogue boxes
image dialogue_normal = "#2c2c2ccc"
image dialogue_good = "#0066ccaa"
image dialogue_bad = "#cc0000aa"

# ====== SIMPLE MAIN MENU SCREEN ======
screen main_menu_screen():
    tag menu
    
    # Add your title screen background image
    add "title_background"
    
    # That's it! Ren'Py will use its default buttons on top of your background

# ====== MODIFIED SAY SCREEN ======
screen say(who, what):
    style_prefix "say"
    
    # Set background based on state
    if dialogue_color_state == "good":
        $ dialogue_bg = "dialogue_good"
    elif dialogue_color_state == "bad":
        $ dialogue_bg = "dialogue_bad"
    else:
        $ dialogue_bg = "dialogue_normal"
    
    window:
        id "window"
        background dialogue_bg
        
        if who is not None:
            window:
                id "namebox"
                style "namebox"
                text who id "who"
        
        text what id "what"

# Chivalry Bar Screen
screen chivalry_bar():
    zorder 100
    frame:
        xalign 1.0
        yalign 0.0
        xpadding 20
        ypadding 10
        background Solid("#00000099")
        
        vbox:
            spacing 5
            text "Chivalry" size 16 color "#FFFFFF"
            
            frame:
                xsize 200
                ysize 25
                background Solid("#333333")
                
                frame:
                    xsize (200 * (chivalry - min_chivalry) / (max_chivalry - min_chivalry))
                    ysize 25
                    background Solid("#4a86e8")
            
            text "[chivalry]/[max_chivalry]" size 14 color "#FFFFFF" xalign 0.5

init python:
    def update_chivalry(value):
        global chivalry
        chivalry += value
        if chivalry > max_chivalry:
            chivalry = max_chivalry
        elif chivalry < min_chivalry:
            chivalry = min_chivalry
        return chivalry
    
    def set_dialogue_color(state):
        global dialogue_color_state
        dialogue_color_state = state
        renpy.restart_interaction()

# ====== HELPER FUNCTIONS ======
label show_character_scene(scene_name):
    show expression scene_name
    return

label show_background(bg_name):
    show expression bg_name
    return

label set_good_dialogue():
    $ set_dialogue_color("good")
    return

label set_bad_dialogue():
    $ set_dialogue_color("bad")
    return

label reset_dialogue_color():
    $ set_dialogue_color("normal")
    return


# ====== THE GAME STARTS HERE ======
label start:
    show screen chivalry_bar()
    
    scene black
    with fade
    
    # Reset dialogue color to normal
    call reset_dialogue_color
    
    # ====== INTRODUCTION - NARRATOR WITH CHARACTER SCENES ======
    call show_character_scene("bg_narrator")
    narrator "This is Terrawood Kingdom, full of laughter, love and life."
    
    call show_character_scene("scene_princess_intro")
    narrator "The princess of this kingdom is Leksei, a beautiful and kind person who captures the hearts of many... including this."
    
    call show_character_scene("scene_intro")
    narrator "This un-sightly knight is known as a player throughout the kingdom, he's always seen with his triage of harlots."
    
    call show_character_scene("scene_princess_intro")
    narrator "It seems that his heart too has been captured by the princess."
    narrator "It will take a lot of work for this young knight to have his love requited..."
    narrator "Are you up to the challenge?"
    
    # ====== FIRST SCENE: PRE-BALL CONVERSATION ======
    call show_background("bg_narrator")
    "Every 6 months there's a ball in Terrawood to celebrate the start and the end of 'hibernation' for a lot of the beloved animals of our kingdom."
    "The first day of spring is in two days, and naturally, everyone is getting ready for the biggest event of our year."
    "The flowers are starting to bloom, the weather is getting warmer, and for MC, a lot of the cuties are finally coming out ;)"
    
    call show_character_scene("scene_loves_intro")
    mc "I really can't believe winter went by so quickly... I barely prepared for the equinox, and honestly.. There's a couple people there I'm not too excited to see"
    
    arlo "Come onnnn stop acting like you don't have fun every ball! You better get your clothes and attitude in check because Mimi is gonna be there ;)"
    
    mc "You know who else is gonna be there? Jessica and Leah and Bethany and Monica--"
    
    arlo "Dude, you really need to fix your act up.. The whole kingdom is going to be a failed relationship before you find someone you really care about"
    
    mc "It's not my fault girls come easy! Besides, there's nobody I really care to impress anyways. But whatever, I'll get myself cleaned up for tomorrow.. We'll see how it goes."
    
    mc "(I wonder what Leksei is gonna be up to at the ball though..)"
    
    # ====== BALL SCENE ======
    call show_background("scene_mimi_interaction")
    "MC walks into the ball and sees a bunch of people laughing having fun, he's minorly annoyed until he looks up and sees already a couple of guys preying on Leksei, with one specific one already wooing her in a chat"
    
    mc "(who even is that guy?? I've never seen him before, these people are so obviously desperate--)"
    
    "Same guy talking to the princess interrupts his thoughts by accidentally walking into him and ruining his clothes with his drink"
    
    fancy_guy "I'm so sorry!! Your clothes are stained. Can I help you with anything??"
    
    menu:
        "Are you kidding me?? I can't stand you people. Watch yourself!":
            $ update_chivalry(-10)
            $ bad_choice_ball = True
            # Set bad dialogue color
            call set_bad_dialogue
            mc "Are you kidding me?? I can't stand you people. Watch yourself!"
            "*chivalry meter goes down*"
            # Reset to normal
            call reset_dialogue_color
            
        "It's fine man. it's just a silly ball I'll survive..":
            $ update_chivalry(10)
            $ bad_choice_ball = False
            # Set good dialogue color
            call set_good_dialogue
            mc "It's fine man. it's just a silly ball I'll survive.."
            "*chivalry meter goes up*"
            # Reset to normal
            call reset_dialogue_color
    
    # ====== TUTORIAL SCENE ======
    call show_character_scene("scene_also_mimi")
    arlo "Oh man, what happened to your shirt?"
    
    if not bad_choice_ball:
        # Good response
        call set_good_dialogue
        mc "This guy spilt his drink on me, it's all good though he said sorry."
        call reset_dialogue_color
        
        arlo "oh I see... hey look the princess is looking at you! Damn she seems a bit impressed? Guess it's since you kept your cool."
        mc "Huh... wow she really is looking at me, people don't usually look at me that way... or at least they haven't in a while, I actually feel kinda good about myself?"
        arlo "Yeah that's what happens when you make good choices man, you act nicely and then people see you as nice... you might even have a shot with the princess at this point heh"
        mc "You think so??? Maybe I should try and win her over..."
        arlo "Well to do that you'll have to keep this up! Keep making good choices and I'm sure she'll notice you! Soon not only the princess but the whole town will start to see you as a true knight! That'll surely win her over."
        mc "You're right... I'm gonna try my best to make things right with the town, no more fooling around."
        arlo "That's what I like to hear!"
        
    else:
        # Bad response
        call set_bad_dialogue
        mc "This stupid guy spilt his fancy drink on me UGH this is SO annoying."
        call reset_dialogue_color
        
        arlo "woah man... calm down, you're making a scene... and look the princess is watching she doesnt seem too happy..."
        
        call set_bad_dialogue
        mc "WHATEVER, I'm out of here."
        call reset_dialogue_color
        
        "*chivalry meter goes down EVEN MORE*"
        $ update_chivalry(-5)
        
        scene black with fade
        call show_background("scene_loves_intro")
        arlo "Man... you really pissed her off, you know if you keep this up people are going to keep seeing you as the lazy player knight that they think you are... you're not being very chivalrous either, if you keep this up soon the whole town's gonna hate you."
        mc "And why should I care..."
        arlo "Well if you keep making bad choices and acting like that you might get kicked out of the kingdom! It happened to one of the other knights years ago..."
        mc "So you're telling me my choices are going to dictate my future in the kingdom??? Ugh maybe I should start trying to be... a better man."
    
    # ====== PRINCESS INSIDE THOUGHTS ======
    call show_character_scene("scene_confrontation")
    if not bad_choice_ball:
        "Leksei looks out of her window..."
        leksei "That knight-- the Knight that nobody seems to take seriously."
        leksei "I initially anticipated the typical noisy and irresponsible behavior as the rumors always claim."
        leksei "Instead, he managed the situation with calmness."
        leksei "He didn't react angrily or create a scene when someone spilt a drink on him. He moves on, which is uncommon to have such grace and patience especially knowing his history."
        leksei "I can't deny it, seeing him act with such self-control surprised me. Maybe there's more to him than the stories, maybe he's trying to change. And if he is, then he's doing a pretty good job."
    else:
        "Leksei slams her door shut and paces angrily..."
        leksei "This is unbelievable, of all places at my gathering."
        leksei "I thought maybe he would just get it together for one night, but instead, he erupted over a simple accident."
        leksei "Yelling and complaining, acting exactly like the irresponsible knight everyone says he is."
        leksei "A Knight should act calm. He should be able to control his emotions, rather he turned himself into an embarrassment."
        leksei "How am I supposed to trust someone like that? A knight should have basic respect. At this rate if he keeps causing problems I might have to banish him."
    
    # ====== MIMI INTERACTION ======
    call show_background("bg_tavern")
    "MC is walking through the town, still thinking about the look Leksei gave him... It seems as though she's paying attention to what decisions you make."
    "He walks by the tavern and goes in for a drink, something he hasn't done for a while..."
    
    call show_character_scene("scene_training")
    mimi "...MC? Is that you?"
    
    mc "(Oh my god. It's Mimi... I knew I'd probably run into one of my old flings at some point, but I didn't expect her to try to talk to me.. She looks pretty cute.)"
    
    mc "Mimi.. Wow. I didn't expect to run into you here tonight."
    
    mimi "Me? I was surprised to see you. You usually come with... well, an entourage. But seeing you alone tonight... I don't know, it made me want to talk to you again."
    
    mc "(Great. Just what I needed. She looks like she's been waiting for this moment since winter... me and Mimi definitely weren't a great match in the past, but looking at her now, I can remember why I put up with it for so long...)"
    
    mimi "MC... I've missed you. I know things ended weirdly, and you probably hate me for how much I complained. I have my own reasons for being mad at you too, but you look quite handsome in that outfit."
    mimi "I was thinking.. Maybe we could ditch this place and catch up where we left off ;)?"
    
    menu:
        "You know I can't say no to a pretty girl like you.":
            $ update_chivalry(-15)
            $ bad_choice_mimi = True
            call set_bad_dialogue
            mc "You know I can't say no to a pretty girl like you."
            call reset_dialogue_color
            
            mimi "You're not worried about ruining your chances with some next girl around here?"
            
            call set_bad_dialogue
            mc "(forcing a grin) Come on, you know I don't care about that stuff."
            call reset_dialogue_color
            
            "*Chivalry meter drops*"
            mc "(...Why do I feel horrible all of a sudden?)"
            
        "Mimi, listen.. I appreciate the sentiment but we both know things can't go back to the way they were.":
            $ update_chivalry(15)
            $ bad_choice_mimi = False
            call set_good_dialogue
            mc "(taking a small step back) Mimi, listen.. I appreciate the sentiment but we both know things can't go back to the way they were."
            call reset_dialogue_color
            
            mimi "...Oh. Is it because of someone else?"
            
            call set_good_dialogue
            mc "I guess you could say that.. But really, I'm just trying to be better lately."
            call reset_dialogue_color
            
            mimi "I see... so I was a bad decision huh.."
            
            call set_good_dialogue
            mc "No—no, that's not it. Someone will be lucky to have you, I just wasn't the best at being too honest with myself in the past."
            mc "I don't want to start anything I know I'm not serious about right now. I want us both to find something more genuine."
            call reset_dialogue_color
            
            mimi "You've been different lately. Kinder. More... real. Whoever the girl is... They're pretty lucky."
            
            call set_good_dialogue
            mc "Thanks. And I hope you find someone who treats you right too. Someone better than who I used to be."
            call reset_dialogue_color
            
            "*Chivalry meter rises*"
            mc "(I wonder if she heard that conversation, she looks amused.)"
    
    # ====== PRINCESS AND MC CONFRONTATION ======
    call show_background("bg_village")
    "After witnessing the tavern interaction, Leksei went for a walk in the village..."
    
    leksei "(softly to herself) The weather is beautiful this time of year... everyone seems happy."
    
    "MC is also walking through the village, mumbling to himself."
    
    mc "(Okay... deep breath. I handled that the best I could. I think. Maybe.)"
    
    call show_character_scene("scene_final")
    leksei "...Oh. MC."
    
    mc "P-Princess Leksei! I— I didn't think anyone else was out here."
    
    leksei "It's alright. I just needed a moment of quiet."
    
    if not bad_choice_mimi:
        leksei "...You seem different."
        mc "Huh? Different how?"
        leksei "When that man spilled his drink on you... you stayed calm. And just now, in the tavern... I saw the way you spoke to Mimi."
        mc "You... heard that?"
        leksei "I wasn't trying to eavesdrop. But it's hard not to notice when someone chooses kindness over pride. You spoke to her gently, honestly, I respect that."
        mc "I— well... I'm trying to do better. Be better. For... reasons."
        leksei "Reasons, hm? Whatever the reason... sincerity looks good on you."
        "*Leksei smiles and walks off, continuing on her path*"
        $ update_chivalry(10)
        mc "(Did she... just compliment me? No way... Maybe this being a good person thing really is paying off.)"
        
    else:
        leksei "I saw you, earlier."
        mc "...Saw me what?"
        leksei "In the tavern, with that girl clinging to you like a vine."
        mc "Princess, it's not what it looked like—"
        leksei "Please. I've heard the rumours of you, how you really do treat women as disposable. Just now, I saw your smile while you led her away.. everything about it screamed insincerity."
        mc "Hey— that's not fair. You don't even know what we were talking about."
        leksei "I know what I saw. I've heard the things you've said about her to others before as well, so I'm surprised at your actions with her after seeing her bat her eyelashes."
        mc "It wasn't like that—"
        leksei "Then prove it. Because from where I was standing? You looked exactly like the man everyone thinks you are."
        $ update_chivalry(-10)
        mc "(Great. Just great. What am I supposed to do now? She hates me!)"
    
    # ====== PRINCESS AND ARLO NEXT DAY ======
    call show_background("scene_nayha_420")
    "MC enters the training grounds, clearly lost in thought."
    
    arlo "Hey! There you are, man. Thought you'd sleep till noon."
    arlo "...So. Something definitely happened."
    
    if not bad_choice_mimi:
        "The princess walks by, it looks like she's going for a stroll around the palace grounds, she turns around and flashes MC and Arlo a smile"
        
        leksei "Good morning boys! Nice to see you MC. Nice to see the kingdom's knights working at it!"
        
        mc "uh. Leksei! Good evenin- uh- Morning! We're getting to it!"
        
        "The princess laughs and walks off."
        
        call show_character_scene("scene_ending")
        arlo "Dude, get it together! You're gonna scare her off with your awkwardness if not your reputation! Hahaha."
        arlo "She did greet you on her own though, lucky guy."
        
        mc "Arlo. Dude. You're not gonna believe this. The princess... actually talked to me last night."
        arlo "WHAT?! ..Talked as in 'politely nodded,' or talked as in 'you didn't embarrass yourself and she actually wanted to keep talking'?"
        mc "The second one! I mean, I think. She told me I seemed... sincere. Said sincerity looks good on me."
        arlo "Bro. BRO. Are you hearing yourself? The PRINCESS— THE LEKSEI— told you she liked your sincerity?! Who even are you?"
        mc "Look, man, I don't know what's happening. It just felt... good. Like I wasn't some joke for once. Like she actually saw me trying."
        arlo "Well, you were trying. You handled Mimi like a gentleman. That's a new look on you."
        mc "I don't know... maybe constantly taking women for granted is finally catching up to me."
        mc "I keep thinking about Leksei. How she talks, how she carries herself... how she looks at people. It's different."
        mc "She deserves someone who isn't a total mess."
        arlo "Haha. You're still a mess. Joking. But maybe if you keep this up people– not just Leksei, will look at you differently."
        mc "You really think I have a chance?"
        arlo "With Leksei? Maybe. But with the village? DEFINITELY! Soon they'll see you as more than a lazy rude player, they'll see you as a true knight."
        arlo "But you gotta stick with it. Kindness isn't a one-time event—it's consistency. Keep your heart straight, and she'll notice, they all will."
        mc "...Thanks, man. I'm gonna try."
        arlo "Good. Now pick up a damn sword and let's train!"
        "They spend the rest of the day training and laughing, MC likes this feeling of not being hated."
        
    else:
        "The princess walks by, on her morning stroll around the palace."
        
        leksei "Good morning Arlo. Good to see the kingdom's knights up and at work."
        
        "MC and her catch eyes for a second. She looks unimpressed, and her gaze instantly fixes back to her path ahead."
        
        call show_character_scene("scene_ending")
        "MC throws a training spear at the ground with a frustrated grunt."
        mc "UGH. I messed up, Arlo. I messed up BAD."
        arlo "Let me guess... Leksei... or is it Mimi? Maybe Bethany?"
        mc "Shut up. Leksei saw me with Mimi. She thinks I'm still the same useless player I've always been."
        arlo "Ooof. Yeah, that'll do it. What the hell were you doing with Mimi anyways? You never even liked her like that."
        mc "I know that! I tried to explain but she just... she looked at me like I was dirt. Said that I really am the man people say I am."
        mc "Ugh..Maybe she's right."
        arlo "Look, man, from the outside? Yeah. It didn't look great. Can you blame her?"
        mc "So what am I supposed to do? Just magically be a new person overnight?"
        arlo "No."
        arlo "You start by making better choices one at a time. People don't change by talking about it— they prove it. And right now? You've got a chance to show her that you actually care. That you can grow."
        mc "...How?"
        arlo "Stop running back to old habits. Stop chasing easy attention. Start doing things that actually matter— help people in the kingdom, train for real, show respect, apologize when you screw up."
        "Arlo pokes MC's forehead."
        arlo "And THINK before you act for once."
        mc "I like her, Arlo. I feel like I'm out of my league here thinking it'll ever happen."
        arlo "Then act like the kind of guy she'd choose, not the guy the whole kingdom jokes about. And more importantly be a better person for YOU, to be the type of person you'd wanna hang around."
        mc "You make it sound so simple."
        arlo "Oh, it's not. You're definitely gonna screw up a few more times."
        "He hands MC a sword."
        arlo "But that's why I'm here. Now get up. Try again."
        mc "Fine... let's get to training."
        "They spend the rest of the day training and blowing off steam. MC has a lot to think about, and a lot he needs to do better."
    
    # ====== BETHANY INTERACTION ======
    call show_background("bg_tavern")
    "MC has been continuing with his knightly duties and striving to be better for the princess."
    "One night at a tavern after a hard day of work Bethany, another old fling corners him."
    
    call show_character_scene("scene_hotel")
    bethany "So it is true? Mimi says you're being a better man now. I don't believe it. Not after what you did to me."
    bethany "You made me feel like I was nothing"
    
    menu:
        "You have every right not to. I know. And I'm sorry.":
            $ update_chivalry(20)
            $ good_choice_bethany = True
            call set_good_dialogue
            mc "You have every right not to."
            mc "I Know. And I'm sorry. I was selfish before and you didn't deserve any of it."
            call reset_dialogue_color
            
            bethany "You're apologizing? And not in a sarcastic way…"
            
            call set_good_dialogue
            mc "Yeah. I hurt you. And if I could take it back, I would. I'm trying to be better now."
            call reset_dialogue_color
            
            bethany "I don't know If I can Forgive you but… Thank you for apologizing."
            "Bethany walks leaving the tavern surprised and oddly impressed."
            
        "I did nothing to you. You're still on about that?":
            $ update_chivalry(-20)
            $ good_choice_bethany = False
            call set_bad_dialogue
            mc "I did nothing to you."
            call reset_dialogue_color
            
            bethany "You used me. Made me think I mattered, then left me aside the moment someone prettier walked by."
            
            call set_bad_dialogue
            mc "You're still on about that? Jeez Bethany, let it go. Who cares."
            call reset_dialogue_color
            
            bethany "You think this is funny?"
            
            call set_bad_dialogue
            mc "A little. Seeing you get upset over something that old? In front of everyone? It's funny."
            call reset_dialogue_color
            
            bethany "You really haven't changed at all."
            "Bethany walks off with tears in her eyes."
    
    "The next day MC gets a note from the princess telling him to meet her by the lake, she says she has something important she wants to discuss."
    
    # ====== FINAL SCENE ======
    call show_character_scene("scene_document")
    
    if chivalry >= good_ending_threshold:
        jump good_ending
    else:
        jump bad_ending

# ====== ENDINGS ======
label good_ending:
    "MC walks down to the docks and sees Leksei there waiting for him, she sees him and smiles."
    
    leksei "Hey MC, thanks for coming!"
    mc "Yeah, of course, what did you want to talk about? It seemed urgent…"
    leksei "Well I wouldn't call it urgent but I just wanted to talk about you, and your place here in the kingdom."
    leksei "I've noticed the ways that you've changed and bettered yourself."
    leksei "In the start of all this you were this disrespectful, lazy knight who everyone was tired of, but now you're none of those things."
    mc "Hearing you say that means a lot, I've been trying my hardest to make my reputation better in the kingdom."
    leksei "Yes, I can see that, and you've done an amazing job. I just wanted to commend you on your efforts, you really have become a true knight."
    mc "W-wow… Thank you… does this mean that you…?"
    leksei "That I what?"
    mc "Like me? Am I finally good enough to win your heart?"
    leksei "Oh… I see… While I appreciate your efforts, I'm sorry but I'm not really interested in anything romantic right now… I really am proud of you though."
    mc "Oh… Well that's okay… I mean I wasn't doing this just to win you over, though it was a good motivator."
    mc "I changed for me, to be better to the people I care about, and even if there's nothing romantic here, you are still someone I care about. And I'm glad that my efforts have paid off."
    leksei "Thank you for understanding, I care about you too, and I'm glad to see you doing so well for yourself."
    leksei "Well, I have to get back to the palace now, but thank you for this chat. It's confirmed that you're a changed man. You better keep it up haha."
    mc "I will. Goodnight Leksei."
    leksei "Goodnight MC."
    
    call show_character_scene("scene_finale")
    "The princess made her way back to the palace, while MC stayed behind to reflect a bit."
    "Though he was a bit sad at being rejected, more than that he was proud of himself. He truly did enjoy the person he had become, it felt good to well… be good."
    "He smiled to himself feeling truly accomplished, any lingering sadness faded away."
    "He was happy to have made more friends, made things right with people in his past, and overall learned to care for those around him."
    "And that ladies and gentlefolk is what happens when you change for the better."
    
    hide screen chivalry_bar
    return

label bad_ending:
    "MC walks down to the lake and sees the princess standing by the dock, he walks over and she turns around, glaring at him hard"
    
    mc "Oh god… this can't be good…"
    mc "H-hey princess.. What's up?"
    leksei "Oh, you finally showed. I've been waiting for you."
    "She says her glare cold as ice."
    mc "Right… sorry for keeping you waiting… What was it you wanted to discuss?"
    leksei "I want to discuss your place in this village. Or well, lack thereof. You have truly made me reach my limit."
    leksei "You have caused so much drama in this kingdom and you really haven't changed at all."
    leksei "Your actions are what got you here so now it's time to face the consequences."
    mc "What… What consequences…"
    leksei "You have left me with no choice but to banish you."
    mc "WHAT?!?! BANISH ME?!??! YOU CAN'T DO THAT!"
    leksei "Actually I can, you forget that I am soon to be the ruler of this kingdom."
    leksei "And I am done turning a blind eye to your behaviours."
    leksei "You have constantly treated the women of this village horribly, using them, leading them on and doing nothing to change your ways."
    leksei "You have brought the entire kingdom's reputation down and THEY want you out. We had a meeting about it earlier today and EVERYONE wants you gone."
    mc "E-even Arlo?"
    leksei "Your friend was the only one to vote against it, but even he can't defend you anymore, he did his best to guide and help you but you didn't listen."
    leksei "This is what happens when you act like an absolute jerk to the people around you! And we will not stand by anymore!"
    mc "P-please! I'll do better! Don't kick me out!"
    leksei "You're out of chances. Pack your bags. I expect you out by dawn."
    
    call show_character_scene("scene_finale")
    "The princess walked away angrily heading back to the palace, MC was left there in shock."
    "He thought long and hard about his actions in the past weeks, and realized that Leksei was right."
    "He really hadn't made an effort to change. And this is the consequence of that."
    "He should have listened to Arlo, to Leksei, he should have taken them seriously."
    "Now he has to leave the kingdom for good."
    "And that ladies and gentlefolk are the consequences of your actions."
    
    hide screen chivalry_bar
    return