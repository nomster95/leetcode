class Solution:
    def numberOfRounds(self, loginTime: str, logoutTime: str) -> int:
        
        login_hour = int(loginTime[0])*10+int(loginTime[1])
        login_min = int(loginTime[3])*10+int(loginTime[4])
        logout_hour = int(logoutTime[0])*10 + int(logoutTime[1])
        logout_min = int(logoutTime[3])*10 + int(logoutTime[4])

        total_login = login_hour*60 + login_min
        total_logout = logout_hour*60 + logout_min
        

        if total_logout>total_login:
            total_time = total_logout-total_login
        else:
            total_time = (1440-total_login)+total_logout

        if total_time<15:
            return 0    
        

        if login_min%15!=0:
                if login_min<15:
                    total_time-=(15-login_min)
                elif 15<login_min<30:
                    total_time-=(30-login_min)
                elif 30<login_min<45:
                    total_time-=(45-login_min)
                else:
                    total_time-=(60-login_min)



        return total_time//15
    


            





        
        