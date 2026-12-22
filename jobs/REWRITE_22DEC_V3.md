# 22 Dec daily run — v3 line-fit rewrites (9 scripts)

Each line now fits its timed slot at 6.5 syllables/s plus 0.15 s per inside pause (tools/syllable_fit.py; `slot_s` added to every voice.json line, ignored by sarvam_tts.py). Full v3 shot tables are at the top of each jobs/<id>/script.md. No voice dispatched, 0 credits.

| script | length | answer / twist | smallest fit margin | main story change |
|---|---|---|---|---|
| valu05 | 16.8 s | 6.7 s | +0.09 s | Kavin asks the question; Paati's own lost monkey cap in the heap (reversal); end line = question only |
| valu06 | 16.0 s | 6.0 s | +0.10 s | Kavin voices the hook question; Kavin's s6 dropped; hug 2.2 s |
| kural03 | 15.0 s | 4.4 s | +0.10 s | kural card 3.4 s (narration starts 1 s early over the chip shot); l1/l4/l6 trimmed |
| malar02 | 15.8 s | 5.9 s | +0.08 s | Malar guesses wrong (crow), Kavin finds the feather; Santa beat dropped |
| p09 | 16.3 s | 8.0 s | +0.03 s | misleading-but-fair clue 2 (night and morning) keeps the moon guess alive; sizzle is the tell |
| p10 | 16.0 s | 5.6 s | +0.05 s | new shape: kids race off and come back in each other's slippers — the answer is the gag |
| y1e03 | 15.0 s | 6.9 s | +0.19 s | false cue (Selvi's tear) before the twist; l1 + l2 fit 4.4 s |
| y4e03 | 15.8 s | 5.2 / 7.4 s | +0.05 s | moving hook, l1+l2 one exchange, calf walks to its mother instead of a side-by-side match, one cow fewer |
| y4e04 | 16.0 s | 8.1 s | +0.14 s | lines halved; Rasathi wanted it as a bell for her goat |

## Changed lines (v2 → v3)

### valu05
- s1 (kavin): பாட்டி! இன்னொரு சாக்ஸ் காணோம்! → **என் சாக்ஸை யார் எடுக்குறா?**
- s2 (malar): நீயே எங்கயாவது போட்டிருப்ப! → **நீயே தொலைச்சிருப்ப!**
- s3 (paati): ஷ்… கட்டிலுக்கு அடியில மணிச்சத்தம்! → **ஷ்… கட்டிலடியில மணிச்சத்தம்!**
- s4 (paati) unchanged: வாலு… மறுபடியும் நீயா?!
- s5 (kavin): குடு வாலு! அது என் சாக்ஸ்! → **குடு வாலு, என் சாக்ஸ்!**
- s6 (malar): ஐயோ! என் காணாமப் போன கைக்குட்டையும் இங்கதான்! → **பாட்டி! உங்க குல்லாவும் இங்கதான்!**
- s7 (paati): உங்க வீட்டுல காணாமப் போன பொருள் கடைசியா எங்க கிடைச்சுது? கமெண்ட்ல சொல்லுங்க! → **உங்க வீட்டு திருடன் யாரு?**

### valu06
- s1 (kavin): வாலு! இதோட மூணாவது தடவை! → **வாலு ஏன் இதையே கொண்டு வர்றான்?**
- s2 (malar): போ வாலு, அது குப்பை. எனக்குப் பரிசு கிடைக்கல. → **அது குப்பை வாலு… பரிசு கிடைக்கல.**
- s4 (paati): அது அவன் படம்டா! அவனுக்கு அது குப்பை இல்ல. → **அது அவன் படம்டி! குப்பை இல்ல.**
- s5 (malar) unchanged: உனக்குப் பிடிச்சிருக்கா, வாலு?
- s7 (paati): உங்க குட்டி வரைஞ்ச படத்தை முதல்ல ரசிச்சது யாரு? → **உங்க குட்டி வரைஞ்சதை முதல்ல ரசிச்சது யாரு?**
- s6 (kavin) DROPPED: பரிசு கிடைக்கலனா என்ன? வாலு முதல் பரிசு கொடுத்துட்டான்!

### kural03
- l1 (caller): பாட்டி! உங்க பேரன் ஆஸ்பத்திரியில! உடனே பணம் அனுப்புங்க! → **பாட்டி, பேரன் ஆஸ்பத்திரியில! பணம் வேணும்!**
- l2 (kamalam) unchanged: இருங்க… வெற்றீ!
- l3 (vetri) unchanged: என்ன பாட்டி?
- l4 (kamalam): ஆஸ்பத்திரியிலயா? அவன் இங்க பல் தேய்ச்சுக்கிட்டு இருக்கான்பா! → **அவன் இங்க பல் தேய்க்கிறான்பா!**
- l5 (narrator) unchanged: எப்பொருள் யார்யார்வாய்க் கேட்பினும், அப்பொருள் மெய்ப்பொருள் காண்ப தறிவு.
- l6 (kamalam): முதல்ல உண்மையைப் பாருங்க, அப்புறம்தான் பணத்தைப் பாருங்க! → **முதல்ல உண்மை, அப்புறம்தான் பணம்!**

### malar02
- m1 (kavin): மலர்! புது வருஷ காலையிலயே ஜன்னல்ல யாரோ டொக் டொக்! → **ஜன்னல்ல யாரு டொக் டொக்?**
- m2 (malar): சாண்டா தாத்தா லேட்டா வந்திருக்காரோ? → **காக்காதான், பயப்படாதே!**
- m3 (kavin): சாண்டாவுக்கு இறகு இருக்குமா? இதோ க்ளூ, பச்சை இறகு! → **காக்காவுக்கு பச்சை இறகா?**
- m4 (malar): ஒரு கிளி! கண்ணாடியில தன்னையே பார்த்து சண்டை போடுது! → **கிளி! தன்னோடயே சண்டை!**
- m5 (kavin): பாவம், கண்ணாடி முன்னாடி என்னை மாதிரியே! → **கண்ணாடி முன்னாடி என்னை மாதிரியே!**
- m7 (malar): உங்க வீட்டுல இப்படிப் பயமுறுத்தின சத்தம் கடைசில என்னவா இருந்துச்சு? கமெண்ட்ல சொல்லுங்க! → **உங்க வீட்டு மர்மச் சத்தம் கடைசில என்ன?**

### p09
- s1 (paati): வட்டமா இருப்பேன், உடம்பெல்லாம் ஓட்டை! நான் யார்? → **வட்டமா இருப்பேன், உடம்பெல்லாம் ஓட்டை!**
- s2 (malar): நிலா! வட்டம், ஓட்டை எல்லாம் இருக்கு! → **நிலா! அதுலயும் ஓட்டை இருக்கு!**
- s3 (paati): சூடான கல்லுல, சுர்ர்னு பிறப்பேன்! → **இரவும் வருவேன், காலையும் வருவேன்!**
- s4 (kavin) unchanged: தோசை!
- s5 (malar): இப்போ பாருங்க, பிறை நிலா! → **இப்போ பிறை நிலா!**
- s6 (kavin) unchanged: இப்போ… அமாவாசை!
- s7 (paati): உங்க குட்டீஸ் தோசையை எந்த ஷேப்ல சாப்பிடுவாங்க? கமெண்ட்ல சொல்லுங்க! → **உங்க வீட்டு தோசை எந்த ஷேப்?**

### p10
- s1 (paati): ரெண்டு பேரும் ஒண்ணாதான் போவோம், ஆனா வீட்டுக்குள்ள மட்டும் வர மாட்டோம்! நாங்க யார்? → **ஒண்ணாப் போவோம், உள்ள வர மாட்டோம்!**
- s2 (kavin): பாட்டியும் தாத்தாவும்! → **எனக்குத் தெரியும்!**
- s3 (paati) unchanged: உன் கால்தான் எங்க வண்டி!
- s4 (kavin) unchanged: செருப்பு!
- s5 (paati): சரி! ஆனா உங்க செருப்பு ஜோடி மாறிக் கிடக்கே! → **பதில் சரி… ஜோடி தப்பு!**
- s6 (malar): அவசரத்துல நம்ம ஜோடிதான் மாறிடுச்சு! → **உன் கால் என் செருப்புல பாதிதான்!**
- s7 (kavin): உங்க வீட்டுல அவசரத்துல யாரு யாரோட செருப்பைப் போட்டுட்டுப் போவாங்க? கமெண்ட்ல சொல்லுங்க! → **உங்க வீட்ல யாரு செருப்பை மாத்திப் போடுவாங்க?**

### y1e03
- l1 (sundaram): பொன்னையா அண்ணே… உங்களுக்குத் தந்தி வந்திருக்கு. → **அண்ணே… தந்தி!**
- l2 (ponnaiyan): ராத்திரியில தந்தியா? ஐயோ… நம்ம மீனாவுக்கு என்னாச்சோ! → **தந்தியா? மீனாவுக்கு என்னாச்சோ!**
- l3 (selvi): இரட்… டை… இரட்டைக் குழந்தை! எல்லாரும் நலம்! → **அண்ணே… இரட்டைக் குழந்தை!**
- l4 (ponnaiyan): ரெண்டு பேத்தியா?! சுந்தரம், முதல் இனிப்பு உனக்குத்தான்! → **ரெண்டு பேத்தி! முதல் இனிப்பு உனக்கு!**
- l5 (sundaram): முப்பது வருஷத்துல… சிரிப்பைக் கொண்டு வந்த முதல் தந்தி இதுதான் அண்ணே! → **முப்பது வருஷத்துல… சிரிப்பு கொண்டு வந்த முதல் தந்தி!**

### y4e03
- l1 (chinnasamy): இந்தக் கன்னுக்குட்டி என்னோடது! → **என் கன்னுக்குட்டி!**
- l2 (ponnamma): இல்லண்ணே! இது என் பசுவோட கன்னு! → **இல்ல, என்னோடது!**
- l3 (thamarai): சண்டை வேண்டாம்… கன்னுக்குட்டியே சொல்லும்! → **கன்னுக்குட்டியே சொல்லும்!**
- l4 (thamarai): கண்ணைச் சுத்தி கருப்பு வட்டம்… அதே வட்டம் இந்தப் பசுவுக்கும்! → **இந்த வட்டம்… எந்தப் பசுவுக்கு?**
- l5 (ponnamma): என் செல்லம்! அம்மாகிட்ட ஓடுது பாரு! → **செல்லம்! அம்மாகிட்ட வந்துட்ட!**
- l6 (chinnasamy): அட… என் பசு செவலையாச்சே! மன்னிச்சுக்கோம்மா! → **அட, என் பசு செவலையாச்சே!**
- l7 (thamarai): உங்க வீட்டுக் குட்டி யாரு மாதிரியே இருக்கு? அம்மாவா, அப்பாவா? → **உங்க வீட்டுக் குட்டி யாரு மாதிரி?**

### y4e04
- l1 (rasathi): இந்தக் கொலுசு என் வாசல்ல கிடந்துச்சு… என்னோடதுதான்! → **என் வாசல்ல கிடந்தது!**
- l2 (lakshmi): இல்லக்கா! நேத்து என் காலுல இருந்து விழுந்தது! → **இல்லக்கா, என்னோடது!**
- l3 (thamarai): சண்டை வேண்டாம் அக்கா… ரெண்டு பேரும் ஒரு காலை ஆட்டுங்க! → **ஒரு காலை ஆட்டுங்க!**
- l4 (thamarai): அதே குட்டி மணிச் சத்தம்… இது லட்சுமி அக்காவோடது! → **லட்சுமி அக்காவோடது!**
- l5 (rasathi): அடடா… நான் வானத்துல இருந்து விழுந்த பரிசுன்னு நினைச்சேன்! → **ஆட்டுக்கு மணியா போடலாம்னு இருந்தேன்!**
- l6 (thamarai): உங்க வீட்ல சத்தத்தை வெச்சே யாரு வர்றாங்கன்னு கண்டுபிடிப்பீங்களா? → **சத்தத்த வெச்சே யாருன்னு சொல்லுவீங்களா?**

## syllable_fit report (all lines fit)
```
== jobs/valu05/voice.json
id    who      syl need s slot s margin  fit
s1    kavin   10.0   1.54   1.80  +0.26  OK
s2    malar    8.0   1.23   1.60  +0.37  OK
s3    paati   12.5   2.07   2.20  +0.13  OK
s4    paati    9.5   1.61   1.70  +0.09  OK
s5    kavin    7.5   1.30   1.80  +0.50  OK
s6    malar   13.0   2.15   2.40  +0.25  OK
s7    paati   10.5   1.62   2.60  +0.98  OK
== jobs/valu06/voice.json
id    who      syl need s slot s margin  fit
s1    kavin   12.0   1.85   2.20  +0.35  OK
s2    malar   14.0   2.30   2.40  +0.10  OK
s4    paati   13.0   2.15   2.60  +0.45  OK
s5    malar   12.0   2.00   2.20  +0.20  OK
s7    paati   19.5   3.00   3.60  +0.60  OK
== jobs/kural03/voice.json
id    who      syl need s slot s margin  fit
l1    caller  17.0   2.92   3.10  +0.18  OK
l2    kamalam   6.0   1.07   1.20  +0.13  OK
l3    vetri    5.0   0.77   1.40  +0.63  OK
l4    kamalam  12.0   1.85   2.20  +0.35  OK
l5    narrator  27.0   4.30   4.40  +0.10  OK
l6    kamalam  14.0   2.30   2.40  +0.10  OK
== jobs/malar02/voice.json
id    who      syl need s slot s margin  fit
m1    kavin    9.0   1.38   2.10  +0.72  OK
m2    malar    9.5   1.61   1.70  +0.09  OK
m3    kavin   10.5   1.62   1.70  +0.08  OK
m4    malar    9.0   1.53   2.50  +0.97  OK
m5    kavin   13.5   2.08   2.40  +0.32  OK
m7    malar   17.5   2.69   3.60  +0.91  OK
== jobs/p09/voice.json
id    who      syl need s slot s margin  fit
s1    paati   15.5   2.53   2.80  +0.27  OK
s2    malar   12.5   2.07   2.10  +0.03  OK
s3    paati   14.0   2.30   2.40  +0.10  OK
s4    kavin    2.0   0.31   1.00  +0.69  OK
s5    malar    6.5   1.00   1.60  +0.60  OK
s6    kavin    6.5   1.15   1.60  +0.45  OK
s7    paati   11.0   1.69   2.60  +0.91  OK
== jobs/p10/voice.json
id    who      syl need s slot s margin  fit
s1    paati   13.0   2.15   2.40  +0.25  OK
s2    kavin    7.5   1.15   1.20  +0.05  OK
s3    paati    9.5   1.46   1.60  +0.14  OK
s4    kavin    3.5   0.54   1.00  +0.46  OK
s5    paati    9.0   1.53   2.20  +0.67  OK
s6    malar   12.5   1.92   2.00  +0.08  OK
s7    kavin   18.0   2.77   3.20  +0.43  OK
== jobs/y1e03/voice.json
id    who      syl need s slot s margin  fit
l1    sundaram   5.0   0.92   2.00  +1.08  OK
l2    ponnaiyan  12.0   2.00   2.40  +0.40  OK
l3    selvi   10.0   1.69   2.20  +0.51  OK
l4    ponnaiyan  14.5   2.38   2.60  +0.22  OK
l5    sundaram  22.5   3.61   3.80  +0.19  OK
== jobs/y4e03/voice.json
id    who      syl need s slot s margin  fit
l1    chinnasamy   7.0   1.08   1.20  +0.12  OK
l2    ponnamma   7.0   1.23   1.30  +0.07  OK
l3    thamarai   9.5   1.46   1.60  +0.14  OK
l4    thamarai  13.0   2.15   2.20  +0.05  OK
l5    ponnamma  12.0   2.00   2.20  +0.20  OK
l6    chinnasamy  11.0   1.84   2.20  +0.36  OK
l7    thamarai  13.0   2.00   3.00  +1.00  OK
== jobs/y4e04/voice.json
id    who      syl need s slot s margin  fit
l1    rasathi   9.5   1.46   1.80  +0.34  OK
l2    lakshmi   8.5   1.46   1.60  +0.14  OK
l3    thamarai   8.0   1.23   1.60  +0.37  OK
l4    thamarai   9.0   1.38   2.30  +0.92  OK
l5    rasathi  15.5   2.38   2.60  +0.22  OK
l6    thamarai  16.0   2.46   2.80  +0.34  OK
```
