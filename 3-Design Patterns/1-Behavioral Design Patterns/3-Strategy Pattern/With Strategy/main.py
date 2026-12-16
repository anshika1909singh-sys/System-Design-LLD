from discountStrategy import DiscountStrategy
from holi import Holi
from diwali import Diwali
from discount_service import DiscountService


diwali_strategy = Diwali()
holi_strategy = Holi()

ds = DiscountService(diwali_strategy)
ds.process(1000)