from PIL import Image



def main(input_path, message):
    """
    Entry point to write a message into an image.
    
    @param input_path: The file path to the source image (str).
    @param message: The text message to hide inside the image (str).
    @return: None
    """
    try:
        write_file(input_path, message)
        print(f"Success! Message hidden. output saved as 'img_message.png'.")
    except Exception as e:
        print(f"An error occurred during encoding: {e}")


def write_file(input_path, message):
    """
    Orchestrates the process of encoding the message into the image.
    It reads the image, converts the message to bits, modifies pixel values, 
    and saves the new image as 'img_message.png'.

    @param input_path: The file path to the source image (str).
    @param message: The string message to encode (str).
    @return: None
    """
    pixels_motable = pixels_list(input_path)
    width, height = image_dimensions(input_path)
    
    bits_list = [bin(ord(i))[2:].zfill(8) for i in message] 
    bits_list_together = "".join(bits_list)

    pixels_modified = bits_of_image_modifier(pixels_motable, bits_list_together)

    new_img = Image.new("RGBA", (width,height))
    new_img.putdata([tuple(pixel) for pixel in pixels_modified])
    new_img.save("img_message.png")


def bits_of_image_modifier(pixels, message_bits):
    """
    Modifies the RGB channels of the pixels based on the message bits.
    If a bit is '1', the pixel value is incremented by 1 (unless it is 255).
    
    @param pixels: A mutable list of pixel data (list of lists).
    @param message_bits: A string of binary digits representing the message (str).
    @return: The modified list of pixel data (list).
    """
    counter = 0
    for i in range(0, int(len(message_bits))):
           for j in range(0, 3):
                if counter == int(len(message_bits)): 
                    break
                elif pixels[i][j] != 255:
                    pixels[i][j] += int(message_bits[counter])
                    counter += 1
    return pixels             


def compare_files(input_path_msg, input_path):
    """
    Compares the modified image with the original image to extract the hidden bits.
    If pixels differ, it assumes a bit '1'. If they are the same, it assumes '0'.
    
    @param input_path_msg: Path to the image containing the hidden message (str).
    @param input_path: Path to the original, unmodified image (str).
    @return: A list of integers (0s and 1s) representing the hidden data (list).
    """
    pixels_motable_msg = pixels_list(input_path_msg)
    pixels_motable_normal = pixels_list(input_path)

    bits_list = []
    pass_num = 0 

    for i in range(0, int(len(pixels_motable_msg))):
        for j in range(0, 3):
            if pass_num == 10:
                break
            if pixels_motable_msg[i][j] != pixels_motable_normal[i][j]:
                pass_num = 0
                bits_list.append(1) 
            else:
                bits_list.append(0) 
                pass_num += 1

 
    return bits_list
    

def read_message(input_path_msg, input_path):
    """
    Decodes and prints the hidden message by comparing the two files.
    
    @param input_path_msg: Path to the image containing the hidden message (str).
    @param input_path: Path to the original, unmodified image (str).
    @return: None (Prints the message to console).
    """

    bits_list = compare_files(input_path_msg, input_path)

    bits_list = [bits_list[i:i+8] for i in range(0, len(bits_list), 8)] #Divide a lista em tuplos de 8, onde se o resto for menor que 8, ele fica tranquilo, menor
    bits_list = bits_list[:-1] 
    bits_list = ["".join(str(bit) for bit in block) for block in bits_list]
    
    char_list = []
    for i in range(len(bits_list)):
        char_list.append(chr(int(bits_list[i], 2)))

    msg = "".join(char_list)

    print("Message: " + msg)


def pixels_list(input_path):
    """
    Extracts raw pixel data from an image file into a mutable list.
    
    @param input_path: The file path to the image (str).
    @return: A list of lists, where each inner list represents RGBA values (list).
    """
    with Image.open(input_path) as f:
        pixels = list(f.getdata())
        pixels_motable = [list(pixel) for pixel in pixels]
    return pixels_motable


def image_dimensions(input_path):
    """
    Retrieves the width and height of an image.
    
    @param input_path: The file path to the image (str).
    @return: A tuple containing (width, height).
    """
    with Image.open(input_path) as f:
        width, height = f.size
    return width, height


if __name__ == "__main__":
    print("Select an option:")
    print("1. Hide a message")
    print("2. Read a message")
    
    choice = input("Enter choice (1 or 2):").strip()

    if choice == '1':
        print("\n--- ENCODING MODE ---")
        img_input = input("Enter the path of the original PNG image (e.g., image.png): ").strip()
        msg_input = input("Enter the message to hide: ")
        main(img_input, msg_input)

    elif choice == '2':
        print("\n--- DECODING MODE ---")
        img_msg_input = input("Enter the path of the image with the message: ").strip()
        img_original_input = input("Enter the path of the original image: ").strip()
        read_message(img_msg_input, img_original_input)

    else:
        print("Invalid choice. Please restart and select 1 or 2.")




