---
layout: homepage
title: Learning hours with a video course
---

# Learning hours with a video course
These learning hours have been made into a video you can show in your session, or simply use as inspiration. Each card links to the free video course and to its learning hours on this site. You can also view this as a [playlist on YouTube](https://www.youtube.com/playlist?list=PL7GpAlmbnHyAEyVy5S9ZrJSMrbsn4dg6W). There is also a video that [explains how to use these videos](https://youtu.be/7dnKYg4lkzI).

<div class="video-course-grid">
{%- for video_course in site.data.video_courses %}
{%- assign course_key = video_course[0] %}
{% include video_course_hover_card.html key=course_key %}
{%- endfor %}
</div>

Videos and other materials are available for many more learning hours as part of a [Technical Coaching Programme]({% link training/full_package.md %}).
