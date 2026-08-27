# lsb-steganography
Hide secret messages within images by using LSB manipulation.

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)

- [X] Convert text to binary (characters -> ASCII -> 8-bit binary strings)
- [x] LSB modification without visual impact (3 bits per pixel, rgb)
- [x] Transparency data preserved during encoding
- [x] Append delimiter for decoding
- [x] Encoder
- [X] Decoder
- [X] GUI for the encoder
- [ ] GUI for the decoder
- [X] Error handling
- [ ] *TBD*

## About

This is a personal project in which I'm implementing the Least Significant Bit steganography for learning purposes. It is not intended for production or security-critical applications.

### GUI

See [`gui.py`](gui.py) for the current implementation.

### Encoder

See [`encoder.py`](encoder.py) for the current implementation.

### Decoder

See [`decoder.py`](decoder.py) for the current implementation.
