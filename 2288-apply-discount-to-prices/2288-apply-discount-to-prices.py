class Solution:
    def discountPrices(self, sentence, discount):
        return ' '.join(
            '$'+format(int(w[1:])*(100-discount)/100,'.2f')
            if w.startswith('$') and w[1:].isdigit() else w
            for w in sentence.split()
        )
        