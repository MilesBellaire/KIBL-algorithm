import inspect
import json
import sys
sys.path.append('../proto')
from proto.analysis_pb2 import *

class Analyzer:
    def __init__(self):
        pass

    def AnalyzeDog(self, dog: DogProto, product: ProductProto) -> ProductAnalysisProto:
        # Need to implement

        return ProductAnalysisProto(productId=product.id, score=5, badIngredients=[], cautionedIngredients=[], goodIngredients=[])

    def AnalyzeCat(self, cat: CatProto, product: ProductProto) -> ProductAnalysisProto:
        # Need to implement

        return ProductAnalysisProto(productId=product.id, score=5, badIngredients=[], cautionedIngredients=[], goodIngredients=[])