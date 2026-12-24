# pypurs: raw
def mapWithIndexArray(f):
    def _go(xs):
        return [f(i)(x) for i, x in enumerate(xs)]

    return _go
