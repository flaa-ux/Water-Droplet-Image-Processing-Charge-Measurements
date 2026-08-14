# Droplet Radius Measurement Script - README 

<!--
WELCOME TO MARKDOWN!
This is a comment. It will not appear in the final document.
To preview what this file looks like, click the "Preview" button in the top right.
-->

# UROP Project | [Fall 2025 -  IAP 2026] | [MIT IMES]

## Overview

<!-- Briefly explain what this script does. What problem does it solve? -->

This script is purposed to process the droplet images and return to the user the droplet radius captured with a high speed camera. The general procedure is as follows. The script will require a path to the slow-motion video of the falling droplets. Users will need to export the video frames by running the script. After all frames are generated, users will be expected to look for a frame with a clear picture of the falling droplet. Once a frame is initialized, users will run the script again and follow the procedures on the terminal to obtain the droplet radius. 

The image processing script works by converting the image into a black and white image. The user will be prompted to enter a brigthness threhold (0 - 255) which tells the program which part of the picture should be labeled "white". All pixels with a brighness value lower than the threshold will be converted to a white pixel and vice versa. Users are also prompted to find the cropping dimension such that the cropped image only contains a single droplet. During each iteration, the user will be able to see the temporary result of their parameter choice. Should they feel satisfied with the current image, the parameter will be stored, and the next prompt will begin. 

## Table of Contents

* Prerequisites 

* Input and Output

* Example Rundown (Usage)


## Prerequisites

<!-- List libraries or software needed to run your script. -->

Before running the script, ensure you have the following installed:

* Minimum Python Version : Python 3.13

* Numpy

* OpenCV2

#### Add the absolute path of the video file at the top of the script
![Add the path to the location of the video file](Readme_images/Prereq1.png)

#### Add the folder name constants for every new video you want to process
![foldername](Readme_images/Constant.png)

#### Define a variable name for the current video 
![videoname](Readme_images/Video_label.png)

<!-- Explain how to actually run the script. Use code blocks for commands. -->

## Input and Output 

The script expects a video file (e.g. mp4 or mov) and a scale image (e.g. jpeg) to output the radius of the droplet in the image 

#### Example of a scale image with clear spacing 
![scale_example](Readme_images/60_micron_scale.bmp)

## Example Rundown(Usage)

<!-- If there are settings to change, list them here. -->

1. After setting up the video paths, go down to the "main" block at the bottom of the Python Script. 

![main_block](Readme_images/main.png)

2. Run the script once and wait until all frames are exported. A folder named "frames_{second_parameter}" will be created with all the video frames

3. Uncomment all lines after the "save_and_retrieve_frames" function and run the script again

![main_block_2](Readme_images/main2.png)

4. Follow the prompt in the terminal and manually set the correct processing parameter (black and white brightness thresholds, cropping dimension).

5. Some of the processed images will appear as such

#### Labeled Black and White Droplet
![black_white_label](Readme_images/labeled_edge_droplet.jpg)

#### Droplet Image with Minimum Enscribed Circle
![droplet_label](Readme_images/minimum_circle_boundary_ori.jpg)

#### Processed Scale Image (Scale lines must be resolved )
![black_white_scale](Readme_images/cropped_scale_image.jpg)

6. After running the script, two folders will appear. The first folder will have the name "{PROCESSED_DROPLET_FOLDER}" and the second folder will have the name "{PROCESSED_SCALE_FOLDER}"

## File Structure

<!-- This helps people understand how your folders are organized. -->

### Charge_Measurement/ </br>
├── processed_data_folders/ &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;   # Generated Figures </br> 
├── raw_data_folders/&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;                    # Raw data </br>
├── src/&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;                              # Source code </br>
├&emsp;|── script.py&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;                         # Main execution script </br>
├&emsp;|── Readme.md&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;                        # Readme File </br>

## Contact

### Student: Fansen [fansencf@mit.edu]

### Supervisor: Thomas Heldt 

<!--

MARKDOWN CHEATSHEET (Delete this section when you are done!)

HEADERS

Big Header (H1)

Medium Header (H2)

Small Header (H3)

EMPHASIS
Bold text
Italic text
Inline code (Use backticks, the key under Esc)

LISTS

Bullet point 1

Bullet point 2

Numbered list 1

Numbered list 2

CODE BLOCKS
Use three backticks (```) before and after your code.
You can specify the language (python, bash, r) for highlighting.

print(&quot;Hello World&quot;)


LINKS
Link Text
====================================================================
-->