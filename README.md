# lsb-steganography
Hide secret messages within images by using LSB manipulation.

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)

- [X] Convert text to binary (characters -> ASCII -> 8-bit binary strings)
- [X] LSB modification without visual impact (3 bits per pixel, rgb)
- [X] Transparency data preserved during encoding
- [X] Append delimiter for decoding
- [X] Encoder
- [X] Decoder
- [X] GUI for the encoder
- [X] GUI for the decoder
- [X] Error handling (missing inputs, file errors)
- [X] Capacity control in encoder
- [ ] Implement capacity control to gui
- [ ] *TBD*

## About

This is a personal project in which I'm implementing the Least Significant Bit steganography for learning purposes. It is not intended for production or security-critical applications.

### GUI

See [`gui.py`](gui.py) for the current implementation.

### Encoder

See [`encoder.py`](encoder.py) for the current implementation.

### Decoder

See [`decoder.py`](decoder.py) for the current implementation.
