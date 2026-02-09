import Rules #imports all our rule objects to this file

round_harmony_pl = Rules.Post_Lexical("-r", "+r", "([uo])\w+([ie])", 3)

text = "buyik gece ritun kulubu"

time = 2

grammar = {round_harmony_pl}
current_text = text
for x in range(1, time):
        old_rules = grammar
        for curr_rule in old_rules:
               current_text = curr_rule.apply(current_text)
               # ascend rule
               round_harmony_l = Rules.Lexical()
               grammar.add(round_harmony_l)
        print("round "+ x + " " + current_text)