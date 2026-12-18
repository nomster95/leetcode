class Solution:
    def maskPII(self, s: str) -> str:
        if s[0].isalpha():
            name,domain = s.split("@")
            first = name[0].lower()
            last = name[-1].lower()
            new_name = first + "*****" + last
            new_domain = ""
            for ch in domain:
                if ch==".":
                    new_domain+="."
                else:
                    if ch.isupper():
                        new_domain+=ch.lower()
                    else:
                        new_domain+=ch

            return new_name + "@" + new_domain

        else:
            last_four = ""
            digits = 0
            for ch in s[::-1]:
                if ch.isdigit():
                    if digits<4:
                        last_four+=ch

                    digits+=1

            if digits==10:
                return "***-***-"+last_four[::-1]
            elif digits==11:
                return "+*-***-***-"+last_four[::-1]
            elif digits==12:
                return "+**-***-***-"+last_four[::-1]
            else:
                return "+***-***-***-"+last_four[::-1]



                



                