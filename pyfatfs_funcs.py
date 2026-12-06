"""مولّد تلقائياً — مكتبة pyfatfs لـ APL.

مكتبة pyfatfs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyfatfs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYFATFS_FUNCS = {
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_أضف_سوبديريكتوري": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.add_subdirectory",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_احذف_دير_ينتري": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.remove_dir_entry",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_جديد": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.new",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_جلب_اتيم": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.get_atime",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_جلب_بارينت_دير": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.get_parent_dir",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_جلب_تشيكسوم": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.get_checksum",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_جلب_حجم": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.get_size",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_جلب_شورت_اسم": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.get_short_name",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_جلب_فول_مسار": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.get_full_path",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_جلب_كتيم": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.get_ctime",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_جلب_كلوستير": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.get_cluster",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_جلب_لونج_اسم": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.get_long_name",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_جلب_متيم": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.get_mtime",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_جلب_ينتري": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.get_entry",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_جلب_ينتري_حجم": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.get_entry_size",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_جلب_ينتريس": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.get_entries",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_ضبط_حجم": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.set_size",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_ضبط_كلوستير": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.set_cluster",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_ضبط_لفن_ينتري": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.set_lfn_entry",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_مارك_يمبتي": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.mark_empty",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_هل_ارتشيف": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.is_archive",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_هل_اقرأ_فقط": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.is_read_only",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_هل_ديريكتوري": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.is_directory",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_هل_سبيسيال": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.is_special",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_هل_سيستيم": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.is_system",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_هل_فولوم_يد": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.is_volume_id",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_هل_هيدين": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.is_hidden",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_هل_يمبتي": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.is_empty",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_والك": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.walk",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_لونج_ديريكتوري_ينتري": "pyfatfs.FATDirectoryEntry.FATLongDirectoryEntry",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_لونج_ديريكتوري_ينتري_أضف_لفن_ينتري": "pyfatfs.FATDirectoryEntry.FATLongDirectoryEntry.add_lfn_entry",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_لونج_ديريكتوري_ينتري_جلب_ينتريس": "pyfatfs.FATDirectoryEntry.FATLongDirectoryEntry.get_entries",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_لونج_ديريكتوري_ينتري_مارك_يمبتي": "pyfatfs.FATDirectoryEntry.FATLongDirectoryEntry.mark_empty",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_لونج_ديريكتوري_ينتري_هل_لفن_ينتري": "pyfatfs.FATDirectoryEntry.FATLongDirectoryEntry.is_lfn_entry",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_لونج_ديريكتوري_ينتري_هل_لفن_ينتري_كومبليت": "pyfatfs.FATDirectoryEntry.FATLongDirectoryEntry.is_lfn_entry_complete",
    "بيفاتفس_FAT_ديريكتوري_ينتري_ماك_لفن_ينتري": "pyfatfs.FATDirectoryEntry.make_lfn_entry",
    "بيفاتفس_FS_معلومات_FS_معلومات": "pyfatfs.FSInfo.FSInfo",
    "بيفاتفس_FS_معلومات_FS_معلومات_بارس_هيدير": "pyfatfs.FSInfo.FSInfo.parse_header",
    "بيفاتفس_بوت_سيكتور_هيدير_FAT_12_بوت_سيكتور_هيدير": "pyfatfs.BootSectorHeader.FAT12BootSectorHeader",
    "بيفاتفس_بوت_سيكتور_هيدير_FAT_32_بوت_سيكتور_هيدير": "pyfatfs.BootSectorHeader.FAT32BootSectorHeader",
    "بيفاتفس_بوت_سيكتور_هيدير_بوت_سيكتور_هيدير": "pyfatfs.BootSectorHeader.BootSectorHeader",
    "بيفاتفس_بوت_سيكتور_هيدير_بوت_سيكتور_هيدير_بارس_هيدير": "pyfatfs.BootSectorHeader.BootSectorHeader.parse_header",
    "بيفاتفس_بي_فات_FS_بي_فات_FS": "pyfatfs.PyFatFS.PyFatFS",
    "بيفاتفس_بي_فات_FS_بي_فات_FS_أغلق": "pyfatfs.PyFatFS.PyFatFS.close",
    "بيفاتفس_بي_فات_FS_بي_فات_FS_إنشاء": "pyfatfs.PyFatFS.PyFatFS.create",
    "بيفاتفس_بي_فات_FS_بي_فات_FS_احذف": "pyfatfs.PyFatFS.PyFatFS.remove",
    "بيفاتفس_بي_فات_FS_بي_فات_FS_جيتسيز": "pyfatfs.PyFatFS.PyFatFS.getsize",
    "بيفاتفس_بي_فات_FS_بي_فات_FS_جيتميتا": "pyfatfs.PyFatFS.PyFatFS.getmeta",
    "بيفاتفس_بي_فات_FS_بي_فات_FS_جيتيب": "pyfatfs.PyFatFS.PyFatFS.gettype",
    "بيفاتفس_بي_فات_FS_بي_فات_FS_جيتينفو": "pyfatfs.PyFatFS.PyFatFS.getinfo",
    "بيفاتفس_بي_فات_FS_بي_فات_FS_ريموفيتري": "pyfatfs.PyFatFS.PyFatFS.removetree",
    "بيفاتفس_بي_فات_FS_بي_فات_FS_ريموفيدير": "pyfatfs.PyFatFS.PyFatFS.removedir",
    "بيفاتفس_بي_فات_FS_بي_فات_FS_سيتينفو": "pyfatfs.PyFatFS.PyFatFS.setinfo",
    "بيفاتفس_بي_فات_FS_بي_فات_FS_ليستدير": "pyfatfs.PyFatFS.PyFatFS.listdir",
    "بيفاتفس_بي_فات_FS_بي_فات_FS_ماكيدير": "pyfatfs.PyFatFS.PyFatFS.makedir",
    "بيفاتفس_بي_فات_FS_بي_فات_FS_وبينبين": "pyfatfs.PyFatFS.PyFatFS.openbin",
    "بيفاتفس_بي_فات_FS_بي_فات_FS_وبيندير": "pyfatfs.PyFatFS.PyFatFS.opendir",
    "بيفاتفس_بي_فات_FS_بي_فات_FS_يكسيستس": "pyfatfs.PyFatFS.PyFatFS.exists",
    "بيفاتفس_بي_فات_FS_بي_فات_بايتات_IOFS": "pyfatfs.PyFatFS.PyFatBytesIOFS",
    "بيفاتفس_بي_فات_FS_وبينير_بي_فات_FS_وبينير": "pyfatfs.PyFatFSOpener.PyFatFSOpener",
    "بيفاتفس_بي_فات_FS_وبينير_بي_فات_FS_وبينير_افتح_فس": "pyfatfs.PyFatFSOpener.PyFatFSOpener.open_fs",
    "بيفاتفس_بي_فات_بي_فات": "pyfatfs.PyFat.PyFat",
    "بيفاتفس_بي_فات_بي_فات_أغلق": "pyfatfs.PyFat.PyFat.close",
    "بيفاتفس_بي_فات_بي_فات_افتح": "pyfatfs.PyFat.PyFat.open",
    "بيفاتفس_بي_فات_بي_فات_افتح_فس": "pyfatfs.PyFat.PyFat.open_fs",
    "بيفاتفس_بي_فات_بي_فات_اقرأ_كلوستير_كونتينتس": "pyfatfs.PyFat.PyFat.read_cluster_contents",
    "بيفاتفس_بي_فات_بي_فات_اكتب_بيانات_إلى_كلوستير": "pyfatfs.PyFat.PyFat.write_data_to_cluster",
    "بيفاتفس_بي_فات_بي_فات_الوكات_بايتات": "pyfatfs.PyFat.PyFat.allocate_bytes",
    "بيفاتفس_بي_فات_بي_فات_بارس_دير_ينتريس_ين_ادريس": "pyfatfs.PyFat.PyFat.parse_dir_entries_in_address",
    "بيفاتفس_بي_فات_بي_فات_بارس_دير_ينتريس_ين_كلوستير_سلسلة": "pyfatfs.PyFat.PyFat.parse_dir_entries_in_cluster_chain",
    "بيفاتفس_بي_فات_بي_فات_بارس_روت_دير": "pyfatfs.PyFat.PyFat.parse_root_dir",
    "بيفاتفس_بي_فات_بي_فات_بارس_لفن_ينتري": "pyfatfs.PyFat.PyFat.parse_lfn_entry",
    "بيفاتفس_بي_فات_بي_فات_بارس_هيدير": "pyfatfs.PyFat.PyFat.parse_header",
    "بيفاتفس_بي_فات_بي_فات_جلب_بيانات_كلوستير_ادريس": "pyfatfs.PyFat.PyFat.get_data_cluster_address",
    "بيفاتفس_بي_فات_بي_فات_جلب_فس_لوكاتيون": "pyfatfs.PyFat.PyFat.get_fs_location",
    "بيفاتفس_بي_فات_بي_فات_جلب_كلوستير_سلسلة": "pyfatfs.PyFat.PyFat.get_cluster_chain",
    "بيفاتفس_بي_فات_بي_فات_حدّث_ديريكتوري_ينتري": "pyfatfs.PyFat.PyFat.update_directory_entry",
    "بيفاتفس_بي_فات_بي_فات_ضبط_فب": "pyfatfs.PyFat.PyFat.set_fp",
    "بيفاتفس_بي_فات_بي_فات_فري_كلوستير_سلسلة": "pyfatfs.PyFat.PyFat.free_cluster_chain",
    "بيفاتفس_بي_فات_بي_فات_فلوش_فات": "pyfatfs.PyFat.PyFat.flush_fat",
    "بيفاتفس_بي_فات_بي_فات_كالك_نوم_كلوستيرس": "pyfatfs.PyFat.PyFat.calc_num_clusters",
    "بيفاتفس_بي_فات_بي_فات_مكفس": "pyfatfs.PyFat.PyFat.mkfs",
    "بيفاتفس_دوس_تاريخ_وقت_دوس_تاريخ_وقت": "pyfatfs.DosDateTime.DosDateTime",
    "بيفاتفس_دوس_تاريخ_وقت_دوس_تاريخ_وقت_ديسيرياليز_تاريخ": "pyfatfs.DosDateTime.DosDateTime.deserialize_date",
    "بيفاتفس_دوس_تاريخ_وقت_دوس_تاريخ_وقت_ديسيرياليز_وقت": "pyfatfs.DosDateTime.DosDateTime.deserialize_time",
    "بيفاتفس_دوس_تاريخ_وقت_دوس_تاريخ_وقت_سيرياليز_تاريخ": "pyfatfs.DosDateTime.DosDateTime.serialize_date",
    "بيفاتفس_دوس_تاريخ_وقت_دوس_تاريخ_وقت_سيرياليز_وقت": "pyfatfs.DosDateTime.DosDateTime.serialize_time",
    "بيفاتفس_دوس_تاريخ_وقت_دوس_تاريخ_وقت_فرومتيميستامب": "pyfatfs.DosDateTime.DosDateTime.fromtimestamp",
    "بيفاتفس_دوس_تاريخ_وقت_دوس_تاريخ_وقت_نو": "pyfatfs.DosDateTime.DosDateTime.now",
    "بيفاتفس_فات_IO_فات_IO": "pyfatfs.FatIO.FatIO",
    "بيفاتفس_فات_IO_فات_IO_أغلق": "pyfatfs.FatIO.FatIO.close",
    "بيفاتفس_فات_IO_فات_IO_ابحث": "pyfatfs.FatIO.FatIO.seek",
    "بيفاتفس_فات_IO_فات_IO_اقرأ": "pyfatfs.FatIO.FatIO.read",
    "بيفاتفس_فات_IO_فات_IO_اكتب": "pyfatfs.FatIO.FatIO.write",
    "بيفاتفس_فات_IO_فات_IO_ترونكات": "pyfatfs.FatIO.FatIO.truncate",
    "بيفاتفس_فات_IO_فات_IO_ريدابل": "pyfatfs.FatIO.FatIO.readable",
    "بيفاتفس_فات_IO_فات_IO_ريدينتو": "pyfatfs.FatIO.FatIO.readinto",
    "بيفاتفس_فات_IO_فات_IO_سيكابل": "pyfatfs.FatIO.FatIO.seekable",
    "بيفاتفس_فات_IO_فات_IO_وريتابل": "pyfatfs.FatIO.FatIO.writable",
    "بيفاتفس_يغت_دوت_ثري_يغت_دوت_ثري": "pyfatfs.EightDotThree.EightDotThree",
    "بيفاتفس_يغت_دوت_ثري_يغت_دوت_ثري_تشيكسوم": "pyfatfs.EightDotThree.EightDotThree.checksum",
    "بيفاتفس_يغت_دوت_ثري_يغت_دوت_ثري_جلب_ونباديد_فيلينام": "pyfatfs.EightDotThree.EightDotThree.get_unpadded_filename",
    "بيفاتفس_يغت_دوت_ثري_يغت_دوت_ثري_ضبط_بيت_اسم": "pyfatfs.EightDotThree.EightDotThree.set_byte_name",
    "بيفاتفس_يغت_دوت_ثري_يغت_دوت_ثري_ضبط_نص_اسم": "pyfatfs.EightDotThree.EightDotThree.set_str_name",
    "بيفاتفس_يغت_دوت_ثري_يغت_دوت_ثري_ماك_8_دوت_3_اسم": "pyfatfs.EightDotThree.EightDotThree.make_8dot3_name",
    "بيفاتفس_يغت_دوت_ثري_يغت_دوت_ثري_هل_8_دوت_3_كونفورم": "pyfatfs.EightDotThree.EightDotThree.is_8dot3_conform",
}

PYFATFS_CONSTS = {
    "بيفاتفس_FAT_LFN_ينكودينج": "pyfatfs.FAT_LFN_ENCODING",
    "بيفاتفس_FAT_OEM_ينكودينج": "pyfatfs.FAT_OEM_ENCODING",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_LFN_ينكودينج": "pyfatfs.FATDirectoryEntry.FAT_LFN_ENCODING",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_OEM_ينكودينج": "pyfatfs.FATDirectoryEntry.FAT_OEM_ENCODING",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_ATTR_LONG_NAME": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.ATTR_LONG_NAME",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_ATTR_LONG_NAME_MASK": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.ATTR_LONG_NAME_MASK",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_ATTR_READ_ONLY": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.ATTR_READ_ONLY",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_ATTR_ارتشيف": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.ATTR_ARCHIVE",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_ATTR_ديريكتوري": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.ATTR_DIRECTORY",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_ATTR_سيستيم": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.ATTR_SYSTEM",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_ATTR_فولوم_ID": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.ATTR_VOLUME_ID",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_ATTR_هيدين": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.ATTR_HIDDEN",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_لياوت": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.FAT_DIRECTORY_LAYOUT",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_هيدير_SIZE": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.FAT_DIRECTORY_HEADER_SIZE",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_FREE_DIR_ENTRY_MARK": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.FREE_DIR_ENTRY_MARK",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_LAST_DIR_ENTRY_MARK": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.LAST_DIR_ENTRY_MARK",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_ديريكتوري_ينتري_MAX_FILE_SIZE": "pyfatfs.FATDirectoryEntry.FATDirectoryEntry.MAX_FILE_SIZE",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_لونج_ديريكتوري_ينتري_FAT_LONG_ديريكتوري_لياوت": "pyfatfs.FATDirectoryEntry.FATLongDirectoryEntry.FAT_LONG_DIRECTORY_LAYOUT",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_لونج_ديريكتوري_ينتري_LAST_LONG_ENTRY": "pyfatfs.FATDirectoryEntry.FATLongDirectoryEntry.LAST_LONG_ENTRY",
    "بيفاتفس_FAT_ديريكتوري_ينتري_FAT_لونج_ديريكتوري_ينتري_LFN_ENTRY_طول": "pyfatfs.FATDirectoryEntry.FATLongDirectoryEntry.LFN_ENTRY_LENGTH",
    "بيفاتفس_FS_معلومات_FS_معلومات_LEAD_SIG_MAGIC": "pyfatfs.FSInfo.FSInfo.LEAD_SIG_MAGIC",
    "بيفاتفس_FS_معلومات_FS_معلومات_TRAIL_SIG_MAGIC": "pyfatfs.FSInfo.FSInfo.TRAIL_SIG_MAGIC",
    "بيفاتفس_FS_معلومات_FS_معلومات_ستروكت_SIG_MAGIC": "pyfatfs.FSInfo.FSInfo.STRUCT_SIG_MAGIC",
    "بيفاتفس_FS_معلومات_FS_معلومات_هيدير_لياوت": "pyfatfs.FSInfo.FSInfo.HEADER_LAYOUT",
    "بيفاتفس_بوت_سيكتور_هيدير_FAT_12_بوت_سيكتور_هيدير_هيدير_لياوت": "pyfatfs.BootSectorHeader.FAT12BootSectorHeader.HEADER_LAYOUT",
    "بيفاتفس_بوت_سيكتور_هيدير_FAT_32_بوت_سيكتور_هيدير_هيدير_لياوت": "pyfatfs.BootSectorHeader.FAT32BootSectorHeader.HEADER_LAYOUT",
    "بيفاتفس_بوت_سيكتور_هيدير_بوت_سيكتور_هيدير_هيدير_لياوت": "pyfatfs.BootSectorHeader.BootSectorHeader.HEADER_LAYOUT",
    "بيفاتفس_بي_فات_FAT_OEM_ينكودينج": "pyfatfs.PyFat.FAT_OEM_ENCODING",
    "بيفاتفس_بي_فات_FS_FAT_OEM_ينكودينج": "pyfatfs.PyFatFS.FAT_OEM_ENCODING",
    "بيفاتفس_بي_فات_SEEK_END": "pyfatfs.PyFat.SEEK_END",
    "بيفاتفس_بي_فات_بي_فات_FAT12_سبيسيال_EOC": "pyfatfs.PyFat.PyFat.FAT12_SPECIAL_EOC",
    "بيفاتفس_بي_فات_بي_فات_FAT16_CLEAN_شوتدون_BIT_MASK": "pyfatfs.PyFat.PyFat.FAT16_CLEAN_SHUTDOWN_BIT_MASK",
    "بيفاتفس_بي_فات_بي_فات_FAT16_DRIVE_ERROR_BIT_MASK": "pyfatfs.PyFat.PyFat.FAT16_DRIVE_ERROR_BIT_MASK",
    "بيفاتفس_بي_فات_بي_فات_FAT32_CLEAN_شوتدون_BIT_MASK": "pyfatfs.PyFat.PyFat.FAT32_CLEAN_SHUTDOWN_BIT_MASK",
    "بيفاتفس_بي_فات_بي_فات_FAT32_DRIVE_ERROR_BIT_MASK": "pyfatfs.PyFat.PyFat.FAT32_DRIVE_ERROR_BIT_MASK",
    "بيفاتفس_بي_فات_بي_فات_FAT_DIRTY_BIT_MASK": "pyfatfs.PyFat.PyFat.FAT_DIRTY_BIT_MASK",
    "بيفاتفس_بي_فات_بي_فات_FAT_TYPE_FAT12": "pyfatfs.PyFat.PyFat.FAT_TYPE_FAT12",
    "بيفاتفس_بي_فات_بي_فات_FAT_TYPE_FAT16": "pyfatfs.PyFat.PyFat.FAT_TYPE_FAT16",
    "بيفاتفس_بي_فات_بي_فات_FAT_TYPE_FAT32": "pyfatfs.PyFat.PyFat.FAT_TYPE_FAT32",
    "بيفاتفس_بي_فات_بي_فات_FAT_TYPE_ونكنون": "pyfatfs.PyFat.PyFat.FAT_TYPE_UNKNOWN",
    "بيفاتفس_يغت_دوت_ثري_FAT_OEM_ينكودينج": "pyfatfs.EightDotThree.FAT_OEM_ENCODING",
    "بيفاتفس_يغت_دوت_ثري_يغت_دوت_ثري_SFN_طول": "pyfatfs.EightDotThree.EightDotThree.SFN_LENGTH",
}

IMPORT_MODULES = ['pyfatfs', 'pyfatfs.BootSectorHeader', 'pyfatfs.DosDateTime', 'pyfatfs.EightDotThree', 'pyfatfs.FATDirectoryEntry', 'pyfatfs.FSInfo', 'pyfatfs.FatIO', 'pyfatfs.PyFat', 'pyfatfs.PyFatFS', 'pyfatfs.PyFatFSOpener']
IMPORT_CHECK = r"(?<![\w.])(?:pyfatfs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYFATFS_HELP = [
    "# pyfatfs - مكتبة pyfatfs للغة APL",
]

_PYFATFS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyfatfs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYFATFS_CONSTS:
        return PYFATFS_CONSTS[word]
    if word in PYFATFS_FUNCS:
        return PYFATFS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYFATFS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYFATFS_TOKEN.sub(_pyfatfs_replace, text)
