"""Rules used for feedback when a verified output is converted to a question."""
import ast
def explain(src,result):
    nodes=list(ast.walk(ast.parse(src)))
    methods={x.attr for x in nodes if isinstance(x,ast.Attribute)}
    keys={x.arg for x in nodes if isinstance(x,ast.keyword)}
    if 'sep' in keys: rule="print qiymatlar orasiga sep da ko‘rsatilgan ajratkichni qo‘yadi."
    elif 'end' in keys: rule="end qator oxirini belgilaydi. Keyingi chiqarish shu belgidan keyin davom etadi."
    elif any(isinstance(x,ast.Global) for x in nodes):rule="global bilan ko‘rsatilgan nomga qiymat berish funksiya tashqarisidagi qiymatni ham yangilaydi."
    elif any(isinstance(x,ast.FunctionDef) for x in nodes):rule="Funksiya tanasi chaqirilganda bajariladi. Funksiya ichidagi lokal nom shu chaqiruvga tegishli."
    elif '#' in src and any(l.lstrip().startswith('#') for l in src.splitlines()):rule="Izoh sifatida yozilgan qator bajarilmaydi. Natijani qolgan buyruqlar belgilaydi."
    elif any(isinstance(x,ast.Slice) for x in nodes):rule="Kesishda boshlanish indeksi kiradi, tugash indeksi kirmaydi. Qadam tanlanadigan belgilarni belgilaydi."
    elif any(isinstance(x,ast.FormattedValue) for x in nodes):rule="f-satr avval qavs ichidagi ifodani hisoblaydi, so‘ng natijani ko‘rsatilgan shaklda chiqaradi."
    elif any(isinstance(x,ast.Mod) for x in nodes):rule="% bo‘lishdan qolgan qoldiqni beradi."
    elif any(isinstance(x,ast.FloorDiv) for x in nodes):rule="// bo‘linmani pastki butun qiymatgacha yaxlitlaydi."
    elif 'strip' in methods:rule="strip satrning ikki chetidagi bo‘sh joylarni olib tashlaydi."
    elif methods:rule="Metod nuqtadan oldingi qiymatga qo‘llanadi. Ketma-ket chaqiruvda keyingi metod avvalgi natija bilan ishlaydi."
    elif any(isinstance(x,ast.Tuple) for x in nodes):rule="Vergul bilan berilgan qiymatlarning tartibi saqlanadi."
    elif any(isinstance(x,ast.Compare) for x in nodes):rule="Taqqoslash natijasi shart bajarilishiga qarab True yoki False bo‘ladi."
    elif any(isinstance(x,ast.BinOp) for x in nodes):rule="Python avval qavs ichidagi ifodalarni, keyin amallarni ularning ustuvorligi bo‘yicha hisoblaydi."
    elif any(isinstance(x,ast.Assign) for x in nodes):rule="Nom o‘qilganda unga shu paytgacha berilgan eng oxirgi qiymat olinadi."
    else:rule="print qavs ichidagi qiymatni matn ko‘rinishida chiqaradi."
    return rule+"\nNatija:\n"+result
