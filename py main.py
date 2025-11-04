#6. Ro‘yxatdagi 5 ta sonlarning yig‘indisini hisoblovchi funksiya yozing.
def sum_of_five_number(number):
    if len(number) != 5:
        raise ValueError("Ro'yxatda 5 ta son kerak.")
    return sum(number)
#7. Matn uzunligini qaytaruvchi funksiya yozing.
def text_length(text):
    return len(text)
#8. Berilgan sonning faktorialini hisoblovchi funksiya yozing.
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)
#9. N ta Fibonacci sonini hosil qilib qaytaruvchi funksiya yozing.
#10. Berilgan ro‘yxatdan faqat juft sonlarni qaytaruvchi funksiya yozing.se
def even_number(number):
    return [num for num in number if num % 2 == 0]+
#11. So‘z palindrom ekanligini tekshiruvchi funksiya yozing.
def is_palindrome(word):
    return word == word[::-1]
#12. Sonni berilgan darajaga oshiruvchi funksiya yozing.
def power(base, exponent):
    return base ** exponent
#13. Ismlar ro‘yxatini bosh harfi katta qilib qaytaruvchi funksiya yozing.
def capitalize_names(names):
    return [name.capitalize() for name in names]
#14. Lug‘atdan eng katta qiymatni qaytaruvchi funksiya yozing.
def max_value(dictionary):
    return max(dictionary.values())
#15. Ro‘yxatdagi qiymatlarni faqat bir martadan qaytaruvchi funksiya yozing.
def unique_values(lst):
    return list(set(lst))
#16. Matndagi so‘zlar sonini hisoblovchi funksiya yozing.
def word_count(text):
    words = text.split()
    return len(words)
#17. Ro‘yxatdagi sonlarning o‘rtacha qiymatini qaytaruvchi funksiya yozing.
#18. Ikki matnni birlashtiruvchi funksiya yozing.
def concatenate_strings(str1, str2):
    return str1 + str2
#19. Ro‘yxatdan faqat musbat sonlarni qaytaruvchi funksiya yozing.
def positive_numbers(lst):
    return [num for num in lst if num > 0] 
#20. Berilgan sonning barcha raqamlari yig‘indisini hisoblovchi funksiya yozing.
def sum_of_digits(n):
    return sum(int(digit) for digit in str(n))
#21. Matndagi eng ko‘p uchraydigan harfni aniqlovchi funksiya yozing.
#22. Ikki ro‘yxat kesishmasini qaytaruvchi funksiya yozing.
def list_intersection(list1, list2):
    return list(set(list1) & set(list2))
#23. Son tub ekanligini tekshiruvchi funksiya yozing.
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
#24. Ro‘yxatni tartiblab, undagi unikal qiymatlarni qaytaruvchi funksiya yozing.
#25. Foydalanuvchidan ism va baholar ro‘yxatini olib, o‘rtacha bahosini hisoblab qaytaruvchi funksiya yozing.0