characters = {"i": {"-r", "+h"}, "u": {"+r", "+h"}, "o": {"+r", "-h"}, "e": {"-r", "-h"}}

class Rule:
        
        def __init__(self, input_feat, output_feat, trigger, n):
                """
                Assigns values to the variables and creates a new Rule.

                Instance attributes:
                - input_feat: the effected input feature
                - output_feat: the desired output feature
                - trigger: regex for the environment for which the rule occurs
                - n: the number of syllables over which the rule can occur
                """
                self.input_feat = input_feat  
                self.output_feat = output_feat
                self.trigger = trigger
                self.n = n
        
        def __str__(self):
                """
                Generates readable version of the Rule object.
                """
                return f"Rule changes {self.input_feat} to {self.output_feat} over {self.n} syllables."
        
class Post_Lexical(Rule):

        def apply_rule(text):
                """
                - represents a phonological rule at the phrase-level
                - looks at "text" blind to spaces between words
                """
                text.replace(" ", "_") #replace all spaces in the text with underscores
                output = ""
                return output

class Lexical(Rule):
        
        def apply_rule(text):
                """
                - represents a phonological rule at the word-level
                - looks at "text" only from word to word, cannot apply across words
                """
                return text
        
class Lexical_Stem(Rule):
        
        def apply_rule(text):
                """
                - represents a phonological rule at the root-level
                - looks at "text" from only the root, separates out by morphemes
                - for now, assume only suffixes, no prefixes, in the dummy language
                """
                return text