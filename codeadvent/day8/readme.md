abcde
abcdea
# word pass

## Based on given example

0:  abcde
1:  abcdea
2:  abcdeacb
3:  abcdeacbedc
4:  abcdeacbedccaed
5:  abcdeacbedccaedebcae
6:  abcdeacbedccaedebcaecdebca
7:  abcdeacbedccaedebcaecdebcaaccdebc
7:  abcdeacbedccaedebcaecdebcaaccdebcdeaccdeb
8:  abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccde
10: abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd
11: abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc

start 60
lenght 8

dceacbed
reverse result = debcaecd

the reverse result is already available at step 6
this reverse string starts at 15 = 6 + 8 + 1 ?
abcdeacbedccaedebcaecdebca

## to get the pass word

1. calculate the start of the string for the the size that is needed to caculate the last step
2. determine what the end of the string would have been
3. reconstruct that string 
4. use the reconstructed string to determine the password.