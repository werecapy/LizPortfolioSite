# A Tale of Combining Two Hyperfixations (Fiber arts and Kindle magic)
I am fed up with looking at bright screens. School, work, grocery shopping, and now hobbies all involve screens. No matter where I turn, a glowing square will be staring back at me. I'm fed up. It's why I bought a kindle to read my books and such. The e-ink screen is much nicer on the eyes and the device dies considerably less because of the technology used to display information. [More on that here (P.S. This is my favorite youtube video ever.)](https://www.youtube.com/watch?v=1qIHCUWAgh4)

Ironic, considering my solution also involves the glowing screen. However, I must subject myself to the pain in order to look at the blinding rectangle less. There is also a bit of code involved too. Having [VS Code](https://code.visualstudio.com/) or any other coding IDE is important to completeing the steps in this article. 

>**WARNING**
>
> As a forewarning, I have jailbroken my kindle, so the process for getting the document on to your device may be a bit different than mine. Please follo the Amazon documentation for sending epubs directly to your kindle devices. Additonally, Calibre does not send over wifi at my domicile, so I will be showing the wired method. 

## Step 1: Finding your pattern 
This can be any pattern, have fun with it! If you already have a PDF, you may still want to reformat it to your liking. If not, skip to [step 5](##step 5). 

I chose this really cute [market bag pattern](https://sheepandstitch.com/pattern/market-bag-knitting-pattern-and-free-video-tutorial/).
## Step 2: Create your Markdown file
Open a new file in VS code and create a file with the ```.md``` extenstion at the end. It signifies to the program that your file will be written in markdown and will be read as such. 
## Step 3: Split everything into headings and sub headings
You can do this however you want, but I would suggest splitting content into this hierarchy
- Title of pattern By Example Author
    - Description/Blurb
    - List of supplies
    - Size Charts (if needed)
    - Useful abbreviations/ tutorials
    - Pattern instructions
        - Your notes
        - Pattern sections (This could be a normal chapter or section depending on the pattern or your prefrence.)
            - Your notes
## Step 4: The Scary Code
<!-- Rewrite this!-->
Just kidding! Markdown is very light weight and human syntax friendly. I'll show you with the hierarchy from above.
```
# Title of pattern By Example Author
## Description/Blurb
Here's a really interesting description
## List of supplies
You're going to need really long needles for this one
## Size Charts (if needed)
>
>|   | x-xx cm | xx-xx cm|
>| --- | --- | --- |
>| s | 23 | 45|
>| m | 65 | 82 |
>| l | 93 | 100 |
## Useful abbreviations/ tutorials
You should put links in here!
## Pattern instructions
If there are no pattern sections, lose the last heading.
### Pattern sections
Sleeves, ribbing, collars, oh my!
```
Here's how it all shakes out.

># Title of pattern By Example Author
>## Description/Blurb
>Here's a really interesting description. You could put the image here. Those are displayed as ```![file/path.jpg]``` 
>>**Tip**: I find it much easier to copy the file path name from the file explorer on the left. 
>## List of supplies
>You're going to need really long needles for this one
>## Size Charts (if needed)
>|   | x-xx cm | xx-xx cm |
>| --- | --- | --- |
>| s | 23 | 45|
>| m | 65 | 82 |
>| l | 93 | 100 |
>## Useful abbreviations/ tutorials
>You should put links in here!
>## Pattern instructions
>If there are no pattern sections, lose the last heading. Charts and such should be converted to svgs for infinite scaleability.
>### Pattern sections
>Sleeves, ribbing, collars, oh my!

It's scarier saying someone is going to have to learn a new language, but it's like learning a new way to format notes! You're reading something written in markdown right now. 

>**A note on images**
>>For creating epubs, it is best to put in vector files (```.svg```) because those images are made up of a bunch of infinitely scaleable points (vectors). Normally, images are made of pixels (rasters), which can degrade the image pretty easily if it gets stretched out or zoomed in very closely. For project images, it may be unavoidable and you will have to use a rastered image.
>>
>>I like to use vectors for lace charts, line diagrams, stitch keys[^stk], and construction instructions (if able). [This is a very basic free one](https://picsvg.com/) I like to use that works in a pinch with only one color. If you don't like the first result, keep playing with the filters. [^img]



For extra formatting things, [here's the link to the documentation](https://www.markdownguide.org/basic-syntax/)

### Metadata
Metadata is kind of boring for most people, but if you want searchabilty, it is a necessary evil. We're going to put a basic YAML serialization in our document. YAML is a format for metadata that is easy for humans to read.  Here's a template to put at the very top of your markdown file
 **You must keep the dashes**
```>
---
title: "My Pattern Title"
author: "Jane Doe"
---
```
This is the most basic YAML setup. If you wish to add more information, look in the footnotes [^md].
## Step 5: The Actual Scary Code
Open terminal in your computer and type in ```brew install pandoc```[^2].This should install a trusted software to convert your markdown files.
Once installed, this is your command template: 
```pandoc yourfile.md -o yourbook.epub --toc --epub-cover-image=cover.jpg```
>**Warning**: Everthing must be in the same folder!

Let's look at the structure of the command. It calls pandoc, lists the original markdown file followed by an open command, and the file name for the new epub follows that. After the new file name a few things are declared. ```-toc``` generates a table of contents for your epub and ```--epub-cover-image=cover.jpg``` sets a 'book' cover.
## Step 6: Calibre
If you don't have it already, download it. Even if you're not actually following the tutorial. It's an amazing personal library resource. 
Exit Koreader on your device and plug it in to your computer. Connect to the documents folder via the ```Connect/share``` button. Select the device you own from the menu and send ONE copy of the file (the epub) to your device. You should be able to select just the epub file.



## Last Step [^ai]

## Footnotes
[^ai]: This article was written with the assistance of GenAI for techincal coding aspects outside of the writer's knowledge. 
[^hb]: IF YOU DO NOT HAVE HOMEBREW INSTALLED, THIS WILL NOT WORK. Run ```/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"``` before all of this. Hit enter to execute the command.

[^stk]: [Stitch Fiddle](stitchfiddle.com) is a great resource for creating your own charts with personalized stitch keys for each chart.

[^img]: If you would like more information on vectors versus rasters, [this link](https://www.geeksforgeeks.org/computer-graphics/vector-vs-raster-graphics/) should provide image examples and a deeper explanation.


[^md]: I'll provide a template for one, but here's a link for another [YAML example](https://pandoc.org/demo/example33/11.1-epub-metadata.html) and a [pandoc manual from Universitat de Valencia](https://www.uv.es/wiki/pandoc_manual_2.7.3.wiki?170)
```>
---
title: "My Pattern Title"
author: "Jane Doe"
lang: en-US
date: "2026-11-24"
rights: "© 2026 Jane Doe"
cover-image: cover.jpg
css: styles.css
toc: true
toc-depth: 4
toc-title: "Table of Contents"
---
```
<!---https://quarto.org/docs/reference/formats/epub.html look at this later toc depth--->
CSS is a special can of worms I would love to get into, however that is a completely different article. 