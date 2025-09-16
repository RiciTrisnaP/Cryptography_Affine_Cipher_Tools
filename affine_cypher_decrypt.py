import math
import os

def affine_cipher_decrypt(hexvalues,m_inv,b,n):
    plain_hex = [hex((m_inv*(int(value,16)-b))%n) for value in hexvalues]
    return plain_hex

def read_image_to_hex(image_path):
    try:
        with open(image_path, "rb") as image:
            byte_data = bytearray(image.read())
        return [hex(byte) for byte in byte_data]
    except FileNotFoundError:
        print("Error: File not found.")
    except ValueError as e:
        print("Error:", e)
    return None

def array_of_hex_to_bytearray(array_of_hex):
    bytearray_data = bytearray()
    for hex_value in array_of_hex:
        byte_value = (
        int(hex_value, 16) if hex_value.startswith("0x") else
        int(hex_value)
        )
        bytearray_data.append(byte_value)
    return bytearray_data

def create_file_from_bytes(file_path, bytes_data):
    try:
        with open(file_path, "wb") as file:
            file.write(bytes_data)
        print("File successfully created:", file_path)
    except Exception as e:
        print("Error:", e)

def main():
   basepath = os.path.dirname(__file__)
   image_path = os.path.join(basepath,"encrypted.jpg")
   n = 256
   m_inv = 73
   b = 107
   hex_values = read_image_to_hex(image_path)
   if hex_values:
       plain_hex = affine_cipher_decrypt(hex_values, m_inv, b, n)
       bytearray_plain = array_of_hex_to_bytearray(plain_hex)
       create_file_from_bytes(image_path, bytearray_plain)

if __name__ == "__main__":
    main()