# ##1-masala
# def salom_ber(ism): return "Assalomu alaykum, "+ism+"!"
# print(salom_ber("Ali"))
# print(salom_ber("Madina"))
# ##2-masala
# def katta_son(a,b): return a if a>b else b
# print(katta_son(10,20))
# print(katta_son(50,30))
# print(katta_son(15,5))
# ##3-masala
# def teskari(matn): return matn[::-1]
# print(teskari("Python"))
# print(teskari("Salom"))
# print(teskari("12345"))
# ##4-masala
# def yigindi(sonlar): return sum(sonlar)
# print(yigindi([1,2,3,4,5]))
# print(yigindi([10,20,30]))
# print(yigindi([]))
# ##5-masala
# def katta_harf(matn): return matn.title()
# print(katta_harf("salom dunyo"))
# print(katta_harf("python dasturlash"))
# print(katta_harf("ali valiyev"))
# ##6-masala
# def tubmi(son):
#     if son<2: return False
#     for i in range(2,int(son**0.5)+1):
#         if son%i==0: return False
#     return True
# print(tubmi(5))
# print(tubmi(10))
# print(tubmi(1))
# print(tubmi(13))
# ##7-masala
# def harf_sanash(matn):
#     lugat={}
#     for harf in matn: lugat[harf]=lugat.get(harf,0)+1
#     return lugat
# print(harf_sanash("hello"))
# print(harf_sanash("python"))
# ##8-masala
# def palindrommi(matn): return matn==matn[::-1]
# print(palindrommi("abba"))
# print(palindrommi("level"))
# print(palindrommi("python"))
# print(palindrommi("1221"))
# ##9-masala
# def kvadratla(sonlar): return [x*x for x in sonlar]
# print(kvadratla([1,2,3,4,5]))
# print(kvadratla([10,20,30]))
# ##10-masala
# def musbat_sonlar(sonlar): return [x for x in sonlar if x>0]
# print(musbat_sonlar([1,-2,3,-4,5]))
# print(musbat_sonlar([-5,-3]))
# print(musbat_sonlar([5,10,15]))
# ##11-masala
# def faktorial(son):
#     natija=1
#     for i in range(1,son+1): natija*=i
#     return natija
# print(faktorial(5))
# print(faktorial(1))
# print(faktorial(10))
# ##12-masala
# def lugat_birlash(lugat1,lugat2):
#     for k in lugat2: lugat1[k]=lugat2[k]
#     return lugat1
# print(lugat_birlash({'a':1,'b':2},{'c':3,'d':4}))
# print(lugat_birlash({'a':10},{'a':20,'b':30}))
# ##13-masala
# def fibonacci(n):
#     ketma_ketlik=[0,1]
#     for i in range(n-2): ketma_ketlik.append(ketma_ketlik[-1]+ketma_ketlik[-2])
#     return ketma_ketlik[:n]
# print(fibonacci(10))
# print(fibonacci(5))
# print(fibonacci(1))
# ##14-masala
# def tekisla(ichki_list):
#     natija=[]
#     for el in ichki_list:
#         if type(el)==list: natija+=tekisla(el)
#         else: natija.append(el)
#     return natija
# print(tekisla([1,[2,3],[4,[5,6]]]))
# print(tekisla([[1,2],[3,[4,5]]]))
# ##15-masala
# def anagrammi(s1,s2): return sorted(s1)==sorted(s2)
# print(anagrammi("listen","silent"))
# print(anagrammi("hello","world"))
# print(anagrammi("abc","cba"))
# ##16-masala
# def dublikat_ochir(lst):
#     natija=[]
#     for x in lst:
#         if x not in natija: natija.append(x)
#     return natija
# print(dublikat_ochir([1,2,3,3,4,5,5]))
# print(dublikat_ochir(['a','b','a','c']))
# ##17-masala
# def eng_kop_takror(lst):
#     m=lst[0]; c=lst.count(m)
#     for x in lst:
#         if lst.count(x)>c: m=x; c=lst.count(x)
#     return m
# print(eng_kop_takror([1,2,3,3,3,2]))
# print(eng_kop_takror(['a','b','a','a']))
# ##18-masala
# def zip_birlash(ro_yxat1,ro_yxat2):
#     natija=[]
#     for i in range(min(len(ro_yxat1),len(ro_yxat2))): natija.append((ro_yxat1[i],ro_yxat2[i]))
#     return natija
# print(zip_birlash(["Ali","Vali","Hasan"],[20,21,19]))
# ##19-masala
# def yigindi_son(n):
#     natija=0
#     for i in range(n+1): natija+=i
#     return natija
# print(yigindi_son(1000000))
# ##20-masala
# def fib_gen(n):
#     a,b=0,1
#     for _ in range(n): yield a; a,b=b,a+b
# for x in fib_gen(10): print(x,end=" ")
# print()
# ##21-masala
# def merge_sort(lst):
#     if len(lst)<=1: return lst
#     m=len(lst)//2
#     chap=merge_sort(lst[:m])
#     ong=merge_sort(lst[m:])
#     natija=[]; i=j=0
#     while i<len(chap) and j<len(ong):
#         if chap[i]<ong[j]: natija.append(chap[i]); i+=1
#         else: natija.append(ong[j]); j+=1
#     return natija+chap[i:]+ong[j:]
# print(merge_sort([64,34,25,12,22,11,90]))
# ##22-masala
# fib_xotira={}
# def fib_mem(n):
#     if n in fib_xotira: return fib_xotira[n]
#     if n<=1: return n
#     fib_xotira[n]=fib_mem(n-1)+fib_mem(n-2)
#     return fib_xotira[n]
# print(fib_mem(50))
# print(fib_mem(70))
# ##23-masala
# def binary_search(lst,nishon):
#     chap,ong=0,len(lst)-1
#     while chap<=ong:
#         m=(chap+ong)//2
#         if lst[m]==nishon: return m
#         if nishon<lst[m]: ong=m-1
#         else: chap=m+1
#     return -1
# arr=[1,2,3,4,5,6,7]
# print(binary_search(arr,4))
# print(binary_search(arr,6))
# print(binary_search(arr,10))
# ##24-masala
# talabalar=[{"ism":"Ali","yosh":20,"ball":85},{"ism":"Vali","yosh":19,"ball":92}]
# print(talabalar)
# ##25-masala
# talabalar=[{"ism":"Ali","yosh":20,"balllar":[80,90,93]},
#            {"ism":"Vali","yosh":19,"balllar":[92,92,92]},
#            {"ism":"Hasan","yosh":21,"balllar":[70,85,85]}]
# print("Barcha talabalar:")
# for t in talabalar:
#     o=sum(t["balllar"])//len(t["balllar"])
#     print(t["ism"],"(",t["yosh"],"yosh) - O'rtacha:",o)
# eng_yaxshi=talabalar[0]
# for t in talabalar:
#     if sum(t["balllar"])//len(t["balllar"])>sum(eng_yaxshi["balllar"])//len(eng_yaxshi["balllar"]): eng_yaxshi=t
# o=sum(eng_yaxshi["balllar"])//len(eng_yaxshi["balllar"])
# print("\nEng yaxshi talaba:")
# print(eng_yaxshi["ism"],"(",eng_yaxshi["yosh"],"yosh) - O'rtacha:",o)
