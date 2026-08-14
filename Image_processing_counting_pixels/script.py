import numpy as np
import cv2
import os 

#Add absolute paths when dealing with new data 
absolute_path_1 = "/Users/fansenfunata/Documents/MIT/Electrical Engineering and Computing/Fall 2025 - Sem 1/UROP - FHN/Code/Image_processing_counting_pixes/raw_video/8x 70 micron.mp4"
absolute_path_2 = "/Users/fansenfunata/Documents/MIT/Electrical Engineering and Computing/Fall 2025 - Sem 1/UROP - FHN/Code/Image_processing_counting_pixes/raw_video/8x 22 v after we fugged up.mp4"
absolute_path_3 = "/Users/fansenfunata/Documents/MIT/Electrical Engineering and Computing/Fall 2025 - Sem 1/UROP - FHN/Code/60_microns_raw_data/8X 60 MICRON .mp4"
absolute_path_4 = "/Users/fansenfunata/Documents/MIT/Electrical Engineering and Computing/Fall 2025 - Sem 1/UROP - FHN/Code/30_micron_rawdata/8X 30 MICRON 3.mp4"
absolute_path_5 = "/Users/fansenfunata/Documents/MIT/Electrical Engineering and Computing/Fall 2025 - Sem 1/UROP - FHN/Code/new_60_micron_raw_data/20000fps_60_micron.mov"
absolute_path_6 = "/Users/fansenfunata/Documents/MIT/Electrical Engineering and Computing/Fall 2025 - Sem 1/UROP - FHN/Code/new_120_microns_raw_data/120_micron_droplet_x3.mov"
absolute_path_7 = "/Users/fansenfunata/Documents/MIT/Electrical Engineering and Computing/Fall 2025 - Sem 1/UROP - FHN/Code/new_30_microns_raw_data/30_micron_droplet_x2.mov"
absolute_path_8 = "/Users/fansenfunata/Documents/MIT/Electrical Engineering and Computing/Fall 2025 - Sem 1/UROP - FHN/Code/30_micron_saline_data/30micron - 8x - 1 percent Saline.mov"
absolute_path_9 = "/Users/fansenfunata/Documents/MIT/Electrical Engineering and Computing/Fall 2025 - Sem 1/UROP - FHN/Code/60_micron_saline_data/60 micron - 8x - 1 percent Saline.mov"
absolute_path_10 = "/Users/fansenfunata/Documents/MIT/Electrical Engineering and Computing/Fall 2025 - Sem 1/UROP - FHN/Code/120_micron_saline_data/120 micron - 8x - 1 percent Saline.mov"

#CHANGE FOLDER NAME WHENEVER WE WANT TO START A NEW DROPLET SAMPLE
PROCESSED_DROPLET_FOLDER = "processed_droplet_images_120_micron_saline"
PROCESSED_SCALE_FOLDER = "processed_scale_images_120_micron_saline"

#load video_file
if not os.path.exists(PROCESSED_DROPLET_FOLDER):
    os.makedirs(PROCESSED_DROPLET_FOLDER)
if not os.path.exists(PROCESSED_SCALE_FOLDER):
    os.makedirs(PROCESSED_SCALE_FOLDER)

#Add video label

VIDEO = cv2.VideoCapture(absolute_path_1)
VIDEO_2 = cv2.VideoCapture(absolute_path_2)
VIDEO_3= cv2.VideoCapture(absolute_path_3)
VIDEO_4 = cv2.VideoCapture(absolute_path_4)
VIDEO_5 = cv2.VideoCapture(absolute_path_5)
VIDEO_6 = cv2.VideoCapture(absolute_path_6)
VIDEO_7 = cv2.VideoCapture(absolute_path_7)
VIDEO_8 = cv2.VideoCapture(absolute_path_8)
VIDEO_9 = cv2.VideoCapture(absolute_path_9)
VIDEO_10 = cv2.VideoCapture(absolute_path_10)

def save_and_retrieve_frames(video, video_file_name):
    """
    Iterates through a video object, saves every frame to a specific directory,
    and returns a list of all frames.
    
    Arguments:
    video           : cv2.VideoCapture object
    video_file_name : String used to name the output directory for frames

    Returns:
    res             : List of numpy arrays representing the video frames.
    """
    res = []
    count = 0
    success, image = video.read()
    print(success)

    if not os.path.exists(f"frames_{video_file_name}"):
        os.makedirs(f"frames_{video_file_name}")

    while success:
        res.append(image)
        full_path = os.path.join(f"frames_{video_file_name}", f"frame{count}.jpg")
        cv2.imwrite(full_path, image) # Save frame
        print(image)
        count += 1
        success, image = video.read() # Read frame

    video.release()
    return res 

def retrieve_frames(video):
    """
    Iterates through a video object and returns a list of frames without 
    saving them to the disk.
    
    Arguments:
    video           : cv2.VideoCapture object

    Returns:
    res             : List of numpy arrays representing the video frames.
    """
    res = []
    count = 0
    success, image = video.read()
    while success:
        res.append(image)
        count += 1
        success, image = video.read() # Read frame

    video.release()
    return res 

#create a greyscale_image : 
def color_to_gray_scale(image):
    """
    Converts a RBG color image to grayscale using OpenCV.
    
    Arguments:
    image           : Numpy array representing the RGB image

    Returns:
    numpy array     : The converted grayscale image.
    """
    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

def save_color_to_gray_scale(image, filename):
    """
    Converts a BGR image to grayscale and saves it to the disk.
    
    Arguments:
    image           : Numpy array representing the BGR image
    filename        : String suffix for the saved file name

    Returns:
    None
    """
    new_gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    cv2.imwrite(f"gray_image_{filename}.jpg", new_gray_image)


def gray_image_difference(image_1, image_2):
    """
    Calculates the absolute difference between two grayscale images at every 
    pixel position.
    
    Arguments:
    image_1         : Numpy array of the first grayscale image
    image_2         : Numpy array of the second grayscale image

    Returns:
    np_array        : A numpy array where each element is the absolute 
                      difference between the corresponding pixels.
    """
    height,width  = len(image_1), len(image_1[0])
    result = []

    for row in range(height):
        temp = []
        for col in range(width):
            temp.append(abs(image_1[row][col] - image_2[row][col]))
        result.append(np.array(temp))
    
    return np.array(result)

def sobel_operator_edge_effect(gray_image):
    """
    Applies the Sobel operator to highlight edges in the image using both 
    X and Y gradients, then saves the result.
    
    Arguments:
    gray_image      : Numpy array representing the grayscale image

    Returns:
    numpy array     : The combined gradient magnitude image (uint8).
    """
    blurred_gray_image = get_gaussian_blur(gray_image)
    sobel_x_gradient = cv2.Sobel(blurred_gray_image, cv2.CV_64F, dx = 1, dy = 0, ksize = 3)
    sobel_y_gradient = cv2.Sobel(blurred_gray_image, cv2.CV_64F, dx = 0, dy = 1, ksize = 3)

    gradient_magnitude = cv2.magnitude(sobel_x_gradient, sobel_y_gradient)

    #convert to uint8
    gradient_magnitude = cv2.convertScaleAbs(gradient_magnitude)
    
    cv2.imwrite("edge_effect_droplet.jpg", gradient_magnitude)
    return gradient_magnitude

def get_gaussian_blur(gray_image):
    """
    Applies a Gaussian blur to the image to reduce high-frequency noise.
    
    Arguments:
    gray_image      : Numpy array representing the grayscale image

    Returns:
    blurred_image   : The Gaussian blurred image.
    """
    blurred_image = cv2.GaussianBlur(gray_image, (5,5), 0)
    return blurred_image

def write_gaussian_blur(gray_image):
    """
    Applies a Gaussian blur to the image and saves the result to disk.
    Returns None 

    Arguments:
    gray_image      : Numpy array representing the grayscale image

    """
    blurred_image = cv2.GaussianBlur(gray_image, (5,5), 0)
    cv2.imwrite("gaussian_blured_droplet.jpg", blurred_image)

# sobel_operator_edge_effect(grey_droplet)
def canny_edge_effect(gray_image, low_threshold, high_threshold):
    """
    Applies the Canny edge detection algorithm to a grayscale image and 
    saves the result to the processed folder.
    
    Arguments:
    gray_image      : Numpy array representing the grayscale image
    low_threshold   : Lower bound for the hysteresis thresholding
    high_threshold  : Upper bound for the hysteresis thresholding

    Returns:
    canny_edge      : Binary image highlighting the edges.
    """
    blurred_gray_image = get_gaussian_blur(gray_image)
    canny_edge = cv2.Canny(blurred_gray_image, low_threshold, high_threshold)
    save_path = os.path.join(PROCESSED_DROPLET_FOLDER , "canny_edge_droplet.jpg")
    cv2.imwrite(save_path, canny_edge)

    return canny_edge

def find_contours(edge_effected_image):
    """
    Detects contours in a binary edge-detected image.
    
    Arguments:
    edge_effected_image : Binary numpy array (e.g., result of Canny)

    Returns:
    contours            : A list of contours found in the image.
    """
    contours, hierarchy = cv2.findContours(edge_effected_image, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    return contours

def draw_contour(edge_affected_image):
    """
    Detects contours and draws them in green on a BGR version of the image, 
    then saves the result. Returns None
    
    Arguments:
    edge_affected_image : Binary numpy array containing edges

    """
    #drawContour only works on colored images 
    contours = find_contours(edge_affected_image)
    image = cv2.cvtColor(edge_affected_image, cv2.COLOR_GRAY2BGR)
    save_path = os.path.join(PROCESSED_DROPLET_FOLDER , "labeled_edge_droplet.jpg")

    cv2.drawContours(image, contours, 0, (0,255,0), 1)
    cv2.imwrite(save_path, image)

def region_of_interest(image, start_x, end_x, start_y, end_y):
    """
    Crops the image to a specific rectangular region and saves the result.
    
    Arguments:
    image           : Numpy array representing the source image
    start_x         : Starting x-coordinate for cropping
    end_x           : Ending x-coordinate for cropping
    start_y         : Starting y-coordinate for cropping
    end_y           : Ending y-coordinate for cropping

    Returns:
    sliced_image    : The cropped numpy array.
    """
    sliced_image = image[start_y: end_y, start_x : end_x]
    save_path = os.path.join(PROCESSED_DROPLET_FOLDER , "cropped_droplet_image.jpg")
    cv2.imwrite(save_path, sliced_image)
    return sliced_image

def return_region_of_interest (image, start_x, end_x, start_y, end_y):
    """
    Crops the image to a specific rectangular region without saving to disk.
    
    Arguments:
    image           : Numpy array representing the source image
    start_x         : Starting x-coordinate
    end_x           : Ending x-coordinate
    start_y         : Starting y-coordinate
    end_y           : Ending y-coordinate

    Returns:
    numpy array     : The cropped image region.
    """
    return image[start_y: end_y, start_x : end_x]

def close_droplet(cropped_image):
    """
    Performs a morphological closing operation to fill small gaps in the 
    detected droplet edges and saves the result.
    
    Arguments:
    cropped_image   : Numpy array of the binary/edge-detected droplet

    Returns:
    closed          : The morphologically closed image.
    """
    kernel = np.ones((11,11), np.uint8)
    closed = cv2.morphologyEx(cropped_image, cv2.MORPH_CLOSE, kernel)
    save_path = os.path.join(PROCESSED_DROPLET_FOLDER , "closed_droplet_image.jpg")

    cv2.imwrite(save_path, closed)
    return closed

def return_close_droplet(cropped_image):
    """
    Performs a morphological closing operation to fill small gaps without
    saving to disk.
    
    Arguments:
    cropped_image   : Numpy array of the binary/edge-detected droplet

    Returns:
    closed          : The morphologically closed image.
    """
    kernel = np.ones((11,11), np.uint8)
    closed = cv2.morphologyEx(cropped_image, cv2.MORPH_CLOSE, kernel)
    return closed

def find_enclosing_circle(cropped_image):
    """
    Calculates the minimum enclosing circle for the contours in the image 
    and draws it on a BGR version of the input.
    
    Arguments:
    cropped_image   : Numpy array (typically binary closed image)

    Returns:
    tuple           : (image_with_circle, radius_int)
    """
    new_image = cv2.cvtColor(cropped_image, cv2.COLOR_GRAY2BGR)

    (x,y), radius = cv2.minEnclosingCircle(find_contours(cropped_image)[0])
    center = (int(x), int(y))
    radius = int(radius)
    save_path = os.path.join(PROCESSED_DROPLET_FOLDER , "minimum_circle_boundary.jpg")

    cv2.circle(new_image, center, radius, (255,0,0), 1)
    cv2.imwrite(save_path,new_image)
    return (new_image,radius)

def enclosing_circle_on_original_image(original_image, edge_efect_droplet, crop_tuple):
    """
    Draws the calculated minimum enclosing circle onto the cropped section 
    of the original image for visualization. Returns None
    
    Arguments:
    original_image      : The original full-sized frame
    edge_efect_droplet  : The edge-detected version of the image
    crop_tuple          : Tuple (x_i, x_f, y_i, y_f) defining the ROI

    """

    x_i, x_f, y_i,y_f = crop_tuple
    original_image_ROI = region_of_interest(original_image, x_i, x_f, y_i,y_f)
    edge_effect_ROI = region_of_interest(edge_efect_droplet, x_i, x_f, y_i,y_f)
    droplet_ROI_closed = close_droplet(edge_effect_ROI)
    new_image = cv2.cvtColor (droplet_ROI_closed, cv2.COLOR_GRAY2BGR)

    (x,y), radius = cv2.minEnclosingCircle(find_contours(droplet_ROI_closed)[0])
    center = (int(x), int(y))
    radius = int(radius)
    save_path =  os.path.join(PROCESSED_DROPLET_FOLDER , "minimum_circle_boundary_ori.jpg")

    cv2.circle(original_image_ROI, center, radius,(255,0,0), 1)
    cv2.imwrite(save_path, original_image_ROI)


def retrieve_droplet_radius(video_frame):
    """
    Estimates the droplet radius from a video frame using Canny edge detection 
    and minimum enclosing circle logic.
    
    Arguments:
    video_frame     : Numpy array of the raw video frame

    Returns:
    radius          : Integer representing the radius in pixels.
    """
    crop_tuple = 640, 900, 0, 480
    x_i, x_f, y_i, y_f = crop_tuple
    grey_droplet = color_to_gray_scale(video_frame)

    edge_effect_droplet = canny_edge_effect(grey_droplet, 20, 100)
    # enclosing_circle_on_original_image(video_frame, edge_effect_droplet, crop_tuple)

    droplet_ROI = region_of_interest(edge_effect_droplet, x_i, x_f, y_i, y_f)
    droplet_ROI_closed = close_droplet(droplet_ROI)

    draw_contour(droplet_ROI_closed)

    enclosing_circle_radius = find_enclosing_circle(droplet_ROI_closed)[1]

    return enclosing_circle_radius

def draw_circle_on_original_image(video_frame):
    """
    Visualizes the detection process by drawing the resulting circle on the 
    original frame (using Canny method). Returns None
    
    Arguments:
    video_frame     : Numpy array of the raw video frame

    """
    crop_tuple = 520, 740, 0, 480
    grey_droplet = color_to_gray_scale(video_frame)
    edge_effect = canny_edge_effect(grey_droplet, 20, 40)

    enclosing_circle_on_original_image(video_frame, edge_effect, crop_tuple)

def draw_circle_on_bw_original_image(video_frame, crop_tuple,brightness_threshold):
    """
    Visualizes the detection process by drawing the resulting circle on the 
    original frame (using BW thresholding method). Returns None
    
    Arguments:
    video_frame          : Numpy array of the raw video frame
    crop_tuple           : Tuple defining ROI (x_start, x_end, y_start, y_end)
    brightness_threshold : Integer threshold for binary conversion

    """
    # crop_tuple = 640, 840, 120, 240
    grey_droplet = color_to_gray_scale(video_frame)
    bw_droplet_image = highlight_droplet_image(grey_droplet, brightness_threshold)

    enclosing_circle_on_original_image(video_frame, bw_droplet_image, crop_tuple)



def retrieve_droplet_radius_bw(video_frame, crop_tuple, bw_threshold, bool_droplet):
    """
    Estimates the droplet radius using binary thresholding, suitable for 
    blurry or dark droplets.
    
    Arguments:
    video_frame     : Numpy array of the raw video frame
    crop_tuple      : Tuple defining ROI (x_start, x_end, y_start, y_end)
    bw_threshold    : Integer brightness threshold
    bool_droplet    : Boolean indicating if morphological closing is needed

    Returns:
    radius          : Integer representing the radius in pixels.
    """
    x_i, x_f, y_i, y_f = crop_tuple
    grey_droplet = color_to_gray_scale(video_frame)

    bw_droplet_image = highlight_droplet_image(grey_droplet, bw_threshold)
    # enclosing_circle_on_original_image(video_frame, edge_effect_droplet, crop_tuple)

    droplet_ROI = region_of_interest(bw_droplet_image, x_i, x_f, y_i, y_f)

    close_droplet_ROI = droplet_ROI
    if bool_droplet: 
        close_droplet_ROI = close_droplet(droplet_ROI)

    draw_contour(close_droplet_ROI)

    enclosing_circle_radius = find_enclosing_circle(close_droplet_ROI)[1]

    return enclosing_circle_radius


def highlight_scale_image(scale_image, threshold):
    """
    Creates a binary black and white image of the scale by thresholding, 
    then saves the result.
    
    Arguments:
    scale_image     : Numpy array of the scale
    threshold       : Integer brightness cutoff

    Returns:
    new_image       : Binary numpy array where the scale is highlighted.
    """
    noise_free_image = get_gaussian_blur(scale_image)
    scale_image_shape = np.shape(scale_image)
    height, width  = scale_image_shape
    new_image = np.zeros(scale_image_shape)
    
    #scans through image, if pixel darker then a certain threshold give maximum brightness
    for row in range(height):
        for col in range(width):
            if noise_free_image[row][col] <= threshold:
                new_image[row][col] = 255
    
    cv2.imwrite("black_and_white_scale_image.jpg", new_image)
    return new_image

def highlight_droplet_image(droplet_image, threshold):
    """
    Creates a binary black and white image of the droplet by thresholding, 
    then saves the result.
    
    Arguments:
    droplet_image   : Numpy array of the droplet
    threshold       : Integer brightness cutoff

    Returns:
    new_image       : Binary numpy array (uint8) where droplet is highlighted.
    """
    noise_free_image = get_gaussian_blur(droplet_image)
    scale_image_shape = np.shape(droplet_image)
    height, width  = scale_image_shape
    new_image = np.zeros(scale_image_shape, dtype = np.uint8)
    
    #scans through image, if pixel darker then a certain threshold give maximum brightness
    for row in range(height):
        for col in range(width):
            if noise_free_image[row][col] <= threshold:
                new_image[row][col] = np.uint8(255)
    
    cv2.imwrite("black_and_white_droplet_image.jpg", new_image)
    return new_image

def return_bw_droplet_image(droplet_image, threshold):
    """
    Creates a binary black and white image of the droplet by thresholding
    without saving to disk.
    
    Arguments:
    droplet_image   : Numpy array of the droplet
    threshold       : Integer brightness cutoff

    Returns:
    new_image       : Binary numpy array (uint8).
    """
    noise_free_image = get_gaussian_blur(droplet_image)
    scale_image_shape = np.shape(droplet_image)
    height, width  = scale_image_shape
    new_image = np.zeros(scale_image_shape, dtype = np.uint8)
    
    #scans through image, if pixel darker then a certain threshold give maximum brightness
    for row in range(height):
        for col in range(width):
            if noise_free_image[row][col] <= threshold:
                new_image[row][col] = np.uint8(255)
    
    return new_image


def crop_scale_image(scale_image, start_x, end_x, start_y, end_y):
    """
    Crops the scale image to a specific region and saves it.
    
    Arguments:
    scale_image     : Numpy array of the scale
    start_x         : Starting x-coordinate
    end_x           : Ending x-coordinate
    start_y         : Starting y-coordinate
    end_y           : Ending y-coordinate

    Returns:
    sliced_image    : The cropped numpy array.
    """
    sliced_image = scale_image[start_y: end_y, start_x : end_x]
    save_path = os.path.join(PROCESSED_SCALE_FOLDER, "cropped_scale_image.jpg")
    cv2.imwrite(save_path, sliced_image)
    return sliced_image

def find_average_pixel_distance (cropped_image, pixel_row):
    """
    Calculates the average pixel distance between lines on the scale by
    scanning a specific row in the binary image.
    
    Arguments:
    cropped_image   : Binary numpy array of the scale
    pixel_row       : Integer index of the row to scan

    Returns:
    average pixel distance  : The average number of pixels between scale markings.
    """
    res = []
    col = 0 

    while col < len(cropped_image[0]):
        if cropped_image[pixel_row][col] == 0 and cropped_image[pixel_row][col-1] == 255:
            #transitions from white to black, start counting
            temp = 0
            while cropped_image[pixel_row][col] == 0 :
                temp = temp + 1
                col = col + 1
                if col == len(cropped_image[0]):
                    break
            res.append(temp)
            temp = 0 
        
        #if we don't see change in color, just add col
        col = col + 1
    
    return int(sum(res[1:])/(len(res) -1))

def calculate_droplet_size (video_frame, pixel_row, brighness_threshold, scale_image, scale_value):
    """
    Calculates the physical size of the droplet in microns using the Canny
    edge detection method.
    
    Arguments:
    video_frame         : Frame containing the droplet
    pixel_row           : Row index for scale calibration
    brighness_threshold : Threshold for scale binary conversion
    scale_image         : Image containing the calibration scale
    scale_value         : Physical distance between scale lines

    Returns:
    int                 : The calculated radius in microns.
    """
    droplet_radius = retrieve_droplet_radius(video_frame)
    gray_scale_image = color_to_gray_scale(scale_image)
    bw_scale = highlight_scale_image(gray_scale_image, brighness_threshold)

    #if image resolution changes, change this value 
    crop_bw_scale = crop_scale_image(bw_scale, 640, 1280, 0, 480)

    #choose pixel_row that has somewhat uniform scale distance 
    scale_pixel = find_average_pixel_distance(crop_bw_scale, pixel_row)

    return int (droplet_radius/scale_pixel * scale_value)

def calculate_droplet_size_bw (video_frame, bw_threshold, crop_tuple, pixel_row,
                                brighness_threshold, scale_image, 
                                scale_value, close_droplet,
                                crop_limit = (640,1280,0,480)):
    """
    Calculates the physical size of the droplet in microns using the binary
    thresholding method (better for blurry droplets).
    
    Arguments:
    video_frame         : Frame containing the droplet
    bw_threshold        : Brightness threshold for the droplet
    crop_tuple          : Droplet ROI coordinates
    pixel_row           : Row index for scale calibration
    brighness_threshold : Threshold for scale binary conversion
    scale_image         : Image containing the calibration scale
    scale_value         : Physical distance between scale lines
    close_droplet       : Boolean for morphological closing
    crop_limit          : Scale ROI coordinates

    Returns:
    droplet_radius                 : The calculated radius in microns.
    """
    droplet_radius = retrieve_droplet_radius_bw(video_frame, crop_tuple, bw_threshold, close_droplet)
    gray_scale_image = color_to_gray_scale(scale_image)
    bw_scale = highlight_scale_image(gray_scale_image, brighness_threshold)

    #if image resolution changes, change this value 
    start_x, end_x, start_y, end_y = crop_limit
    crop_bw_scale = crop_scale_image(bw_scale, start_x, end_x, start_y, end_y)

    #choose pixel_row that has somewhat uniform scale distance 
    scale_pixel = find_average_pixel_distance(crop_bw_scale, pixel_row)
    return int(droplet_radius/scale_pixel * scale_value)

def obtain_image_res (image):
    """
    Returns height and width of image that we are interested in
    """
    return (len(image), len(image[0]))

def processed_bw_droplet(image_frame,scale_image, droplet_parameter, scale_parameter):
    """
    Orchestrates the processing of a droplet image frame using provided parameters.
    It calculates and prints the droplet radius in pixels and microns.
    
    Arguments:
    image_frame       : The video frame containing the droplet
    scale_image       : The image containing the calibration scale
    droplet_parameter : Dictionary of tuned parameters for droplet detection
    scale_parameter   : Dictionary of tuned parameters for scale detection

    Returns:
    None
    """
    #Split droplet parameters : 
    bw_threshold = droplet_parameter["droplet_threshold"]
    crop_tuple = droplet_parameter["crop_tuple"]
    close_droplet = droplet_parameter["close"]

    copied_image = np.array([row[:] for row in image_frame])
    #Retrieve droplet radius
    droplet_pixel = retrieve_droplet_radius_bw(copied_image, crop_tuple, bw_threshold, close_droplet)
    draw_circle_on_bw_original_image(copied_image, crop_tuple, bw_threshold)
    print(f"The droplet pixel radius is {droplet_pixel} pix")

    pixel_row = scale_parameter["pixel_row"]
    scale_value = scale_parameter["scale_value"]
    scale_threshold = scale_parameter["scale_threshold"]
    scale_crop_tuple = scale_parameter["crop_tuple"]

    copied_image_2 = np.array([row[:] for row in image_frame])
    droplet_radius = calculate_droplet_size_bw(copied_image_2,bw_threshold,
                                               crop_tuple, pixel_row, scale_threshold, scale_image, 
                                               scale_value, close_droplet, scale_crop_tuple)
    print(f"The droplet radius is {droplet_radius} microns")


def find_droplet_parameters(video_frame):
    """
    Interactively determines the optimal parameters for droplet detection 
    via user input and OpenCV window feedback.
    
    Arguments:
    video_frame       : The sample frame to tune parameters on

    Returns:
    dict              : Dictionary containing 'droplet_threshold', 'crop_tuple', 
                        and 'close' (boolean).
    """

    experiment_parameter = {}
    #TODO
    gray_frame = color_to_gray_scale(video_frame)
    #First step, adjust threshold

    print("Adjusting Brighness Threshold for Droplet")
    print("----------------------------------------------")
    threshold_satisfied = False
    while not threshold_satisfied : 
        threshold = np.uint8(input("Please enter the brightness threshold for the droplet image: "))
        bw_droplet = return_bw_droplet_image(gray_frame, threshold)

        cv2.imshow("bw_droplet_image(press any key to exit)", bw_droplet)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        cv2.waitKey(1)

        user_input = input("Did the droplet appear clearly on screen (y/n):  ")
        threshold_satisfied = True if user_input == "y" else False

        if user_input == "y":
            print(f"Brightness Threshold Recorded at uint8({threshold})")
    
    experiment_parameter["droplet_threshold"] = threshold
    
    print ("=============================================")
    print("Adjusting Cropping Coordinates")
    print("----------------------------------------------")

    #second_step, adjust cropping_distance
    cropping_drop_satisfied = False
    loop_count = 0
    while not cropping_drop_satisfied: 
        if not loop_count:
            print(f"The image dimension is, height :{obtain_image_res(video_frame)[0]}, width:{obtain_image_res(video_frame)[1]} ")
            
        cropping_tuple = input("Enter cropping tuple x_start, x_end, y_start, y_end seperated by commas e.g. 180,200,0,480: ")
        list_of_str_coord = cropping_tuple.split(",")
        
        coords = tuple(int(x) for x in list_of_str_coord)

        x_start, x_end, y_start, y_end = coords
        bw_droplet_roi = return_region_of_interest(bw_droplet, x_start, x_end,
                                                   y_start, y_end)
        
        cv2.imshow("cropped_bw_droplet_image(press any key to exit)", bw_droplet_roi)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        cv2.waitKey(1)

        user_input = input("Did the droplet appear clearly on screen (y/n):  ")
        cropping_drop_satisfied = True if user_input == "y" else False
        if user_input == "y":
            print(f"Cropping Coordinates recorded at {(coords)}")
        else:
            print("-----------------------------------")

        loop_count+= 1 

    experiment_parameter["crop_tuple"] = coords

    print("=============================================")
    #third_step. Check if droplet is closed
    user_input_0 = input("Enter y if there was no gap in droplet else n : ")
    closed_bw_droplet = bw_droplet
    if user_input_0 == "n":
        closed_bw_droplet = return_close_droplet(bw_droplet_roi)

        cv2.imshow("cropped_bw_droplet_image(press any key to exit)", closed_bw_droplet)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        cv2.waitKey(1)
        user_input= input("Is the droplet perfectly closed after closing function? (y/n): ")
        if user_input == "n":
            print("Droplet Image unclear, please find a better threshold")
        else:
            print("Droplet succesfully found!")
        
        experiment_parameter["close"] = True
    else:
        experiment_parameter["close"] = False

    return experiment_parameter

def return_blue_line_on_image(bw_scale_image, pixel_row):
    """
    Draws a horizontal blue line on a given row of the image to assist 
    with checking scale alignment.
    
    Arguments:
    bw_scale_image    : Binary numpy array of the scale
    pixel_row         : Integer row index to draw the line on

    Returns:
    scale_tuple_format: BGR image with the line drawn.
    """
    image_copy = np.array([np.array(row[:]) for row in bw_scale_image]) 
    height,width = len(bw_scale_image), len(bw_scale_image[0])
    red_color_tuple = (np.uint8(255), np.uint8(0), np.uint8(0))
    scale_tuple_format = cv2.cvtColor(image_copy, cv2.COLOR_GRAY2BGR)

    for col in range(width):
        scale_tuple_format[pixel_row][col] = red_color_tuple
    
    return scale_tuple_format


def find_scale_parameters(scale_image):
    """
    Interactively determines the optimal parameters for scale/calibration 
    detection via user input and OpenCV window feedback.

    Arguments:
    scale_image       : The image of the calibration scale

    Returns:
    dict              : Dictionary containing 'scale_threshold', 'crop_tuple',
                        'pixel_row', and 'scale_value'.
    """

    experiment_parameter= {}

    grey_scale = color_to_gray_scale(scale_image)

    print("Adjusting Brighness Threshold for Scale")
    print("----------------------------------------------")
    threshold_satisfied = False
    while not threshold_satisfied : 
        threshold = np.uint8(input("Please enter the brightness threshold for the scale image: "))
        bw_scale = return_bw_droplet_image(grey_scale, threshold)

        cv2.imshow("bw_droplet_image(press any key to exit)", bw_scale)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        cv2.waitKey(1)

        user_input = input("Did the scales appear clearly on screen (y/n):  ")
        threshold_satisfied = True if user_input == "y" else False

        if user_input == "y":
            print(f"Brightness Threshold Recorded at uint8({threshold})")
    
    experiment_parameter["scale_threshold"] = threshold
    print ("=============================================")
    print("Adjusting Cropping Coordinates")
    print("----------------------------------------------")
    #second_step, adjust cropping_distance

    cropping_scale_satisfied = False
    loop_count = 0
    while not cropping_scale_satisfied: 
        if not loop_count:
            print(f"The image dimension is, height :{obtain_image_res(scale_image)[0]}, width:{obtain_image_res(scale_image)[1]} ")
            
        cropping_tuple = input("Enter cropping tuple x_start, x_end, y_start, y_end seperated by commas e.g. 180,200,0,480: ")
        list_of_str_coord = cropping_tuple.split(",")
        
        coords = tuple(int(x) for x in list_of_str_coord)

        x_start, x_end, y_start, y_end = coords
        bw_scale_roi = return_region_of_interest(bw_scale, x_start, x_end,
                                                   y_start, y_end)
        
        cv2.imshow("cropped_bw_droplet_image(press any key to exit)", bw_scale_roi)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        cv2.waitKey(1)

        user_input = input("Are the scales on screen uniformly seperated (y/n):  ")
        cropping_scale_satisfied = True if user_input == "y" else False
        if user_input == "y":
            print(f"Cropping Coordinates recorded at {(coords)}")
        else:
            print("-----------------------------------")

        loop_count+= 1 

    experiment_parameter["crop_tuple"] = coords

    #Adjusting pixel row to loop through 

    print("=========================================================")
    print("Choosing Pixel Row to loop Through")
    print("---------------------------------------------------------")

    pixel_row_chosen = False 
    loop_count = 0 
    while not pixel_row_chosen :
        if not loop_count : 
            print(f"The image height is {obtain_image_res(scale_image)[0]} pixels")
        
        pixel_row = int(input("Enter the pixel row on scale: "))
        red_line_on_image = return_blue_line_on_image(bw_scale_roi, pixel_row)

        cv2.imshow("line_on_bw_droplet_image(press any key to exit)", red_line_on_image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        cv2.waitKey(1)

        user_input = input("Did the line coincides with all scales on the row (y/n)? ")
        pixel_row_chosen = True if user_input == "y" else False

        if user_input == "y":
            print(f"Pixel Row chosen at {pixel_row}")
            print("==============================================")
    
    experiment_parameter["pixel_row"] = pixel_row

    print("SCALE SEPERATION DISTANCE")
    print("------------------------------------------------")
    #ENTER SCALE VALUE FOR EACH SEPEARTION
    scale_value = int(input("What is the seperation distance between each lines on the scale? "))
    experiment_parameter["scale_value"] = scale_value

    return experiment_parameter
 

if __name__ == "__main__":
    
    # General Working Procedure:

    # # 1. Retrieve frames from the video
    # save_and_retrieve_frames(VIDEO_10, "120_micron_saline")

    # 2. Uncomment all these lines after all video frames get exported
    frames_120_micron = retrieve_frames(VIDEO_10)
    frame = frames_120_micron[81]

    frame_to_be_used = np.array([row[:] for row in frame])

    #Put the scale_image directory on this line 
    scale_image = cv2.imread("120_micron_saline_data/120_micron_saline_scale.bmp")  

    droplet_param = find_droplet_parameters(frame_to_be_used)
    scale_param = find_scale_parameters(scale_image)

    new_frame = np.array([row[:] for row in frame])
    processed_bw_droplet(new_frame,scale_image, droplet_param, scale_param)

    pass


    




