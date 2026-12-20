
# Enigma

This project is a simplified copy of the Enigma machine used during the World War II.

## Features

- Users can configure the plugboard and rotors before starting the program.

- Encryption and decryption work in the same way. Users can encrypt and decrypt messages at any time.

- Users can change the plugboard and rotor configurations at any time

- The plugboard configuration is automatically save in the `config.json` file and can be reused  the next time the program is launched.

- Some features of the original Enigma machine are implemented in this project:
   - Each letters can be swapped before encryption using the plugboard
   - The rotors rotate after each letter is encrypted or decrypted, following the original Enigma machine's rotation mechanism.

- After each encryption or decryption, the current positions of the rotors are displayed

- Users can save the results of their Encryption or Decryption into a file

- An encrypted message cannot be decrypted without the correct plugboard and rotors configuration.

---

## How It Works

Users will be promped to configure the plugboard and rotors.

Once the configuration is completed, users can encrypt or decrypt messages.

The rotor positions change after each letter of the message is encrypted or decrypted, making the encryption stronger.

After that, the program prompt the users if they want to save the result to a file and if they want to continue or reconfigure the machine or exit.

If users want to continue, the currenct positions af the rotors are displayed and the program will prompt again the next message to encrypt or decrypt. 

An encrypted message cannot be decrypted without the correct configuration of plugboard and rotors, so, make sure using the correct plugboard configuration and make sure too to remember the position of the rotors displayed before the encryption of the message. Only these cofiguration can decrypt an encrypted message.

Users can reconfigure the plugboard and rotors at any time.

---

## Project Structure

```text
enigma/
|
|--- main.py
|--- LICENSE
|--- README.md
|
|--- src/
|    |--- utils/
|    |    |--- __init__.py
|    |    |--- check_config.py
|    |    |--- configuration.py
|    |    |--- file_saver.py
|    |    |--- get_rotors_position.py
|    |    |--- getter.py
|    |    |--- setter.py
|    |
|    |--- common/
|         |--- __init__.py
|         |--- constants.py
|
|--- one_file/
|    |--- one_file.py
|    |--- README.md
|
|--- Screenshot/
|    |--- Screenshot-1.png
|    |--- Screenshot-2.png
|    |--- Screenshot-3.png
|    |--- Screenshot-4.png
|
|--- Backup/
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/M-Christan/enigma.git
```

Move into the directory

```bash
cd enigma
```

Run the program

```bash
python main.py
```

No additional packages are required

---

## Usage

Launch the program

```bash
python main.py
```

On the first launch, users must configure the plugboard.

If a valid `config.json` file exists in the `common` directory, users can reuse the previously saved configuration by selecting one of the following options:

```text
Do you want to configure a new plugboard or use the saved one
1) Configure a new one
2) Use the plugboard already saved
3) Exit
```

After that, users are prompted to configure the initial position of rotors.

After each encryption or decryption, the program asks users whether they want to save the result

```text
Would you want to save the result to a file
1) Yes
2) No
```

After that, the program ask users whether the want to continue, reconfigure the machine, or exit

```text
What's next
1) Continue
2) Reconfigure
3) Exit
```

Users can stop the program at any time by entering `\exit` instead of a message message to encrypt or decrypt.

## Limitations

Current limitations include:

- The program is still a simplified simulation of the original Enigma machine and currently supports only three rotors.

- Spaces, digits and non-litterals characters are not supported

- No graphical user interface

---

## License

This project is licensed under the MIT License.

Feel free to use, modify, and distribute this project in accordance with the license terms.

See the `LICENSE` file for more information.
