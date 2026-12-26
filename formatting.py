def format_state(state):
    return f"[{format_amplitude(state[0])}, {format_amplitude(state[1])}]"


def format_amplitude(amplitude):
    real = amplitude.real
    imag = amplitude.imag

    if abs(real) < 0.0000000001:
        real = 0
    if abs(imag) < 0.0000000001:
        imag = 0

    if imag == 0:
        return f"{real:.3g}"
    if real == 0:
        return f"{imag:.3g}i"
    return f"{real:.3g}{imag:+.3g}i"
