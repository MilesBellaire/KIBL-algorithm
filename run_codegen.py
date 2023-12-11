import subprocess
import os

current_dir = os.getcwd()
protobuf_dir = os.path.join(current_dir, 'Protobuf')
proto_dir = os.path.join(current_dir, 'Proto')

subprocess.call([
    'python', '-m', 'grpc_tools.protoc',
    '-I', protobuf_dir,
    '--python_out', proto_dir,
    '--pyi_out', proto_dir,
    '--grpc_python_out', proto_dir,
    os.path.join(protobuf_dir, 'analysis.proto')
])