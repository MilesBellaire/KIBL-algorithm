import sys
sys.path.append('./proto')
sys.path.append('./analysis')
from concurrent import futures
import logging
import grpc
from proto.analysis_pb2 import *
from proto.analysis_pb2_grpc import *
from analysis.analyzer import *


class AnalysisServicer(AnalysisServicer):    
    def AnalyzeProductsDog(self, request: AnalyzeProductsDogRequest, context) -> AnalyzeProductsResponse:

        response = AnalyzeProductsResponse()
        for product in request.product:
            analysis = Analyzer().AnalyzeDog(request.dog, product)
            response.analysis.append(analysis)

        return AnalyzeProductsResponse(analysis=[analysis])
    
    def AnalyzeProductsCat(self, request: AnalyzeProductsCatRequest, context) -> AnalyzeProductsResponse:

        response = AnalyzeProductsResponse()
        for product in request.product:
            analysis = Analyzer().AnalyzeCat(request.cat, product)
            response.analysis.append(analysis)

        return response


def serve():
    port = "50051"
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    add_AnalysisServicer_to_server(AnalysisServicer(), server)
    server.add_insecure_port("[::]:" + port)
    server.start()
    print("Server started, listening on " + port)
    server.wait_for_termination()


if __name__ == "__main__":
    logging.basicConfig()
    serve()
